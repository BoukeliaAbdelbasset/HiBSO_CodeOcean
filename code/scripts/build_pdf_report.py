#!/usr/bin/env python3
"""Build a consolidated PDF execution report and SHA-256 manifest for HiBSO.

Designed for Code Ocean offline reproducible runs (and local runs).
Uses ReportLab when installed, falling back cleanly to Matplotlib PdfPages.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def collect_results(results_dir: Path) -> tuple[list[dict[str, Any]], str, str]:
    """Load case metrics JSON files and smoke/pytest logs from results_dir."""
    cases: list[dict[str, Any]] = []
    case_root = results_dir / "case_reports"
    if case_root.exists():
        for metrics_path in sorted(case_root.glob("*/metrics_*.json")):
            data = json.loads(metrics_path.read_text(encoding="utf-8"))
            sample_id = data.get("sample_id", metrics_path.parent.name)
            edge_path = metrics_path.parent / f"edges_{sample_id}.csv"
            data["_edge_csv"] = str(edge_path) if edge_path.exists() else None
            cases.append(data)

    smoke_log = ""
    smoke_path = results_dir / "smoke_test.log"
    if smoke_path.exists():
        smoke_log = smoke_path.read_text(encoding="utf-8", errors="replace").strip()

    pytest_log = ""
    pytest_path = results_dir / "pytest.log"
    if pytest_path.exists():
        pytest_log = pytest_path.read_text(encoding="utf-8", errors="replace").strip()

    return cases, smoke_log, pytest_log


def _fmt(val: Any, digits: int = 4) -> str:
    if val is None:
        return "—"
    if isinstance(val, float):
        if np.isnan(val):
            return "—"
        return f"{val:.{digits}f}"
    return str(val)


def write_sha256_manifest(results_dir: Path, out_pdf: Path) -> Path:
    """Write sha256_manifest.json covering all generated outputs (excluding itself)."""
    manifest_path = results_dir / "sha256_manifest.json"
    files: dict[str, dict[str, Any]] = {}
    for p in sorted(results_dir.rglob("*")):
        if not p.is_file() or p.resolve() == manifest_path.resolve():
            continue
        rel = p.relative_to(results_dir).as_posix()
        files[rel] = {
            "bytes": p.stat().st_size,
            "sha256": sha256_file(p),
        }
    payload = {
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "primary_report": out_pdf.name,
        "file_count": len(files),
        "files": files,
    }
    manifest_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return manifest_path


def build_with_matplotlib(
    cases: list[dict[str, Any]],
    smoke_log: str,
    pytest_log: str,
    out_pdf: Path,
) -> None:
    """Render a clean multi-page PDF report using Matplotlib PdfPages."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.backends.backend_pdf import PdfPages

    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    out_pdf.parent.mkdir(parents=True, exist_ok=True)

    with PdfPages(out_pdf) as pdf:
        # Page 1: Executive summary + KPI table
        fig = plt.figure(figsize=(8.5, 11.0), facecolor="white")
        fig.text(0.07, 0.93, "HiBSO Offline Reproducible Execution Report", fontsize=17, fontweight="bold", color="#0F172A")
        fig.text(0.07, 0.898, f"Hierarchical Broken-Spline Operator (Code Ocean Verification)  •  {timestamp}", fontsize=9.5, color="#475569")

        ax_line = fig.add_axes([0.07, 0.885, 0.86, 0.002])
        ax_line.axis("off")
        ax_line.axhline(0.5, color="#0F766E", linewidth=2.0)

        # KPI summary line
        n_cases = len(cases)
        n_pass = sum(1 for c in cases if str(c.get("trust_badge", "")).upper().startswith(("GREEN", "PASS", "CONF")))
        total_s = sum(float(c.get("wall_s") or 0.0) for c in cases)
        kpi_text = (
            f"Cases Executed: {n_cases}    |    "
            f"Total Case Runtime: {total_s:.1f} s    |    "
            f"High-Confidence Trust Badges: {n_pass}/{n_cases}"
        )
        fig.text(0.07, 0.855, kpi_text, fontsize=10, fontweight="bold", color="#1E293B")

        # Table of cases
        fig.text(0.07, 0.815, "1. Summary of Executed Cases", fontsize=12, fontweight="bold", color="#0F172A")
        if cases:
            cols = ["Sample ID", "N (in)", "Holes", "B", "Global p", "TFCE Edges", "BH Edges", "Trust", "Time (s)"]
            rows = []
            for c in cases:
                rows.append([
                    str(c.get("sample_id", "")),
                    str(c.get("n_in_domain", "")),
                    str(c.get("n_holes", "")),
                    str(c.get("B", "")),
                    _fmt(c.get("global_fwer_p"), 4),
                    str(c.get("n_tfce_fwer", 0)),
                    str(c.get("n_cluster_bh", 0)),
                    str(c.get("trust_badge", "—")),
                    _fmt(c.get("wall_s"), 1),
                ])
            ax_tbl = fig.add_axes([0.05, 0.56, 0.90, 0.24])
            ax_tbl.axis("off")
            tbl = ax_tbl.table(cellText=rows, colLabels=cols, loc="upper center", cellLoc="center")
            tbl.auto_set_font_size(False)
            tbl.set_fontsize(7.5)
            tbl.scale(1.0, 1.5)
            for (r, col), cell in tbl.get_celld().items():
                if r == 0:
                    cell.set_facecolor("#0F766E")
                    cell.set_text_props(color="white", fontweight="bold")
                elif r % 2 == 0:
                    cell.set_facecolor("#F1F5F9")
                cell.set_edgecolor("#CBD5E1")
        else:
            fig.text(0.07, 0.77, "No case metrics JSON files found.", fontsize=9.5, color="#B91C1C")

        # Smoke test & Pytest summary
        fig.text(0.07, 0.51, "2. Automated Verification Logs", fontsize=12, fontweight="bold", color="#0F172A")
        smoke_tail = "\n".join(smoke_log.splitlines()[-8:]) if smoke_log else "(smoke_test.log not found)"
        pytest_tail = "\n".join(pytest_log.splitlines()[-8:]) if pytest_log else "(pytest.log not found)"
        fig.text(0.07, 0.48, "Smoke test tail:", fontsize=9.5, fontweight="bold", color="#334155")
        fig.text(0.07, 0.34, smoke_tail, fontsize=7.5, family="monospace", va="top", color="#1E293B",
                 bbox=dict(boxstyle="round,pad=0.5", facecolor="#F8FAFC", edgecolor="#CBD5E1"))
        fig.text(0.07, 0.28, "Pytest tail:", fontsize=9.5, fontweight="bold", color="#334155")
        fig.text(0.07, 0.245, pytest_tail, fontsize=7.5, family="monospace", va="top", color="#1E293B",
                 bbox=dict(boxstyle="round,pad=0.5", facecolor="#F8FAFC", edgecolor="#CBD5E1"))

        fig.text(0.07, 0.05, "Note: All outputs are generated offline by code/run without network access.", fontsize=8, color="#64748B")
        pdf.savefig(fig)
        plt.close(fig)

        # Subsequent pages: One visual summary page per case
        for c in cases:
            sid = str(c.get("sample_id", "unknown"))
            fig = plt.figure(figsize=(8.5, 11.0), facecolor="white")
            fig.text(0.07, 0.935, f"Case Report: {sid}", fontsize=15, fontweight="bold", color="#0F172A")
            sub = (
                f"Null: {c.get('null_used', '—')}  |  B={c.get('B', '—')}  |  "
                f"Trust: {c.get('trust_badge', '—')} ({c.get('trust_reason', '')})"
            )
            fig.text(0.07, 0.905, sub[:120], fontsize=8.5, color="#475569")

            # Spatial plot from edges CSV
            edge_csv = c.get("_edge_csv")
            if edge_csv and Path(edge_csv).exists():
                edf = pd.read_csv(edge_csv)
                ax1 = fig.add_axes([0.08, 0.45, 0.40, 0.40])
                sc = ax1.scatter(edf["mid_x"], edf["mid_y"], c=edf["Z_GCIE"], s=5, cmap="viridis", alpha=0.8)
                ax1.set_title("Calibrated Edge Z_GCIE", fontsize=10, fontweight="bold")
                ax1.set_aspect("equal", adjustable="datalim")
                ax1.tick_params(labelsize=7)
                fig.colorbar(sc, ax=ax1, fraction=0.046, pad=0.04)

                ax2 = fig.add_axes([0.55, 0.45, 0.39, 0.40])
                ax2.scatter(edf["mid_x"], edf["mid_y"], c="#CBD5E1", s=3, alpha=0.5, label="Non-significant")
                cav = edf[edf["cavity_rim"] == 1]
                if len(cav):
                    ax2.scatter(cav["mid_x"], cav["mid_y"], c="#F59E0B", s=8, alpha=0.85, label="Cavity rim")
                sig = edf[edf["tfce_fwer"] == 1]
                if len(sig):
                    ax2.scatter(sig["mid_x"], sig["mid_y"], c="#DC2626", s=12, alpha=0.95, label="TFCE-FWER sig.")
                ax2.set_title(f"Significant Interfaces ({len(sig)} edges)", fontsize=10, fontweight="bold")
                ax2.set_aspect("equal", adjustable="datalim")
                ax2.tick_params(labelsize=7)
                ax2.legend(fontsize=7, loc="best", frameon=True)

            # GoF axes bar chart if present
            gof = c.get("gof_axes") or {}
            numeric_gof = {k: float(v) for k, v in gof.items() if isinstance(v, (int, float)) and not np.isnan(v)}
            if numeric_gof:
                ax_g = fig.add_axes([0.12, 0.24, 0.78, 0.14])
                keys = list(numeric_gof.keys())
                vals = [numeric_gof[k] for k in keys]
                ax_g.barh(keys, vals, color="#0F766E", alpha=0.85)
                ax_g.set_title("Conformal / Goodness-of-Fit Diagnostic Axes", fontsize=9.5, fontweight="bold")
                ax_g.tick_params(labelsize=7.5)
                ax_g.grid(axis="x", linestyle="--", alpha=0.4)

            # Key metrics footer box
            ag = (c.get("boundary_agreement") or {}).get("tfce_fwer") or {}
            lines = [
                f"n_in_domain = {c.get('n_in_domain')}   n_interior_edges = {c.get('n_interior_edges')}   n_cavity_rim_edges = {c.get('n_cavity_rim_edges')}   n_holes = {c.get('n_holes')}",
                f"global_fwer_p = {_fmt(c.get('global_fwer_p'), 4)}   n_tfce_fwer = {c.get('n_tfce_fwer')}   n_cluster_bh = {c.get('n_cluster_bh')}   n_cluster_by = {c.get('n_cluster_by')}   n_cont_ebh = {c.get('n_cont_ebh')}",
            ]
            if ag:
                lines.append(
                    f"Boundary agreement (TFCE-FWER): F1@1l = {_fmt(ag.get('f1_1l'), 3)}   "
                    f"F1@2l = {_fmt(ag.get('f1_2l'), 3)}   Hom. FAR = {_fmt(ag.get('hom_far'), 4)}   Cav. FAR = {_fmt(ag.get('cav_far'), 4)}"
                )
            rao = c.get("rao_lm")
            if rao:
                lines.append(
                    f"Rao-LM ({rao.get('region')}): rank={rao.get('constraint_rank')}   "
                    f"T_LM={_fmt(rao.get('t_lm_obs'), 3)}   p_LM={_fmt(rao.get('p_lm_vs_surr'), 4)}"
                )
            fig.text(0.07, 0.16, "\n".join(lines), fontsize=8.0, family="monospace", va="top", color="#1E293B",
                     bbox=dict(boxstyle="round,pad=0.6", facecolor="#F8FAFC", edgecolor="#CBD5E1"))
            pdf.savefig(fig)
            plt.close(fig)


def build_with_reportlab(
    cases: list[dict[str, Any]],
    smoke_log: str,
    pytest_log: str,
    out_pdf: Path,
) -> None:
    """Render consolidated PDF using ReportLab when installed."""
    from reportlab.lib import colors
    from reportlab.lib.pagesizes import letter
    from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
    from reportlab.lib.units import inch
    from reportlab.platypus import Paragraph, Preformatted, SimpleDocTemplate, Spacer, Table, TableStyle

    out_pdf.parent.mkdir(parents=True, exist_ok=True)
    doc = SimpleDocTemplate(str(out_pdf), pagesize=letter, leftMargin=0.6 * inch, rightMargin=0.6 * inch,
                            topMargin=0.6 * inch, bottomMargin=0.6 * inch)
    styles = getSampleStyleSheet()
    code_style = ParagraphStyle("CodeSmall", parent=styles["Code"], fontSize=7, leading=9)
    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    story = [
        Paragraph("HiBSO Offline Reproducible Execution Report", styles["Title"]),
        Paragraph(f"Hierarchical Broken-Spline Operator  •  {timestamp}", styles["Normal"]),
        Spacer(1, 12),
        Paragraph("1. Summary of Executed Cases", styles["Heading2"]),
    ]

    if cases:
        header = ["Sample ID", "N (in)", "Holes", "B", "Global p", "TFCE", "BH", "Trust", "Time (s)"]
        table_data = [header]
        for c in cases:
            table_data.append([
                str(c.get("sample_id", "")),
                str(c.get("n_in_domain", "")),
                str(c.get("n_holes", "")),
                str(c.get("B", "")),
                _fmt(c.get("global_fwer_p"), 4),
                str(c.get("n_tfce_fwer", 0)),
                str(c.get("n_cluster_bh", 0)),
                str(c.get("trust_badge", "—")),
                _fmt(c.get("wall_s"), 1),
            ])
        tbl = Table(table_data, repeatRows=1)
        tbl.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#0F766E")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTSIZE", (0, 0), (-1, -1), 8),
            ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#CBD5E1")),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F1F5F9")]),
            ("ALIGN", (1, 0), (-1, -1), "CENTER"),
        ]))
        story.append(tbl)
    else:
        story.append(Paragraph("No case metrics JSON files found.", styles["Normal"]))

    story.append(Spacer(1, 14))
    story.append(Paragraph("2. Smoke Test Log (tail)", styles["Heading2"]))
    story.append(Preformatted("\n".join(smoke_log.splitlines()[-12:]) or "(not found)", code_style))
    story.append(Spacer(1, 10))
    story.append(Paragraph("3. Pytest Log (tail)", styles["Heading2"]))
    story.append(Preformatted("\n".join(pytest_log.splitlines()[-12:]) or "(not found)", code_style))

    for c in cases:
        story.append(Spacer(1, 14))
        story.append(Paragraph(f"Case: {c.get('sample_id', 'unknown')}", styles["Heading2"]))
        ag = (c.get("boundary_agreement") or {}).get("tfce_fwer") or {}
        rao = c.get("rao_lm") or {}
        lines = [
            f"Null: {c.get('null_used')} | Trust: {c.get('trust_badge')} ({c.get('trust_reason')})",
            f"n_in={c.get('n_in_domain')} | interior_edges={c.get('n_interior_edges')} | cavity_rim={c.get('n_cavity_rim_edges')} | holes={c.get('n_holes')}",
            f"global_fwer_p={_fmt(c.get('global_fwer_p'), 4)} | TFCE={c.get('n_tfce_fwer')} | BH={c.get('n_cluster_bh')} | BY={c.get('n_cluster_by')} | cont_eBH={c.get('n_cont_ebh')}",
        ]
        if ag:
            lines.append(
                f"Agreement (TFCE-FWER): F1@1l={_fmt(ag.get('f1_1l'), 3)} | F1@2l={_fmt(ag.get('f1_2l'), 3)} | "
                f"HomFAR={_fmt(ag.get('hom_far'), 4)} | CavFAR={_fmt(ag.get('cav_far'), 4)}"
            )
        if rao:
            lines.append(
                f"Rao-LM ({rao.get('region')}): rank={rao.get('constraint_rank')} | "
                f"T_LM={_fmt(rao.get('t_lm_obs'), 3)} | p_LM={_fmt(rao.get('p_lm_vs_surr'), 4)}"
            )
        story.append(Preformatted("\n".join(lines), code_style))

    doc.build(story)


def main() -> int:
    ap = argparse.ArgumentParser(description="Build consolidated HiBSO execution PDF report and SHA-256 manifest.")
    ap.add_argument("--results-dir", type=Path, required=True, help="Directory containing smoke_test.log, pytest.log, and case_reports/.")
    ap.add_argument("--out-pdf", type=Path, required=True, help="Output PDF file path.")
    args = ap.parse_args()

    results_dir = args.results_dir.resolve()
    out_pdf = args.out_pdf.resolve()
    cases, smoke_log, pytest_log = collect_results(results_dir)

    try:
        import reportlab  # noqa: F401
        build_with_reportlab(cases, smoke_log, pytest_log, out_pdf)
        backend = "reportlab"
    except Exception:
        build_with_matplotlib(cases, smoke_log, pytest_log, out_pdf)
        backend = "matplotlib"

    manifest = write_sha256_manifest(results_dir, out_pdf)
    print(f"[build_pdf_report] backend={backend} cases={len(cases)} pdf={out_pdf} manifest={manifest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

