#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Independent 4-Stage Academic Textbook Reviewer & Quality Gate Script (OHEC A+ 2564)."""
import os, re, sys

FORBIDDEN_TERMS = [
    "มโนทัศน์", "สถาปัตยกรรม", "ผูกงบ", "ผ่าตัดบัญชี", "ชำแหละตัวเลข",
    "งบแสดงฐานะการเงิน", "งบแสดงการเปลี่ยนแปลงส่วนของเจ้าของ"
]

def run_independent_audit(html_path):
    text = open(html_path, encoding="utf-8").read()
    size_kb = len(text.encode("utf-8")) / 1024
    found_forbidden = [w for w in FORBIDDEN_TERMS if w in text]
    ev_tags = sorted(set(re.findall(r"EV-\d{2}-\d{2}", text)))
    raw_latex = re.findall(r"\\frac|\\sum|\$\$", text)
    checks = {
        "gate1_evidence_tags (>=10)": len(ev_tags) >= 10,
        "gate2_worked_examples (>=3)": len(re.findall(r"ตัวอย่างการคำนวณที่", text)) >= 3,
        "gate2_analytics_3tier": all(k in text for k in ["Excel", "Power BI", "Python", "<pre>"]),
        "gate3_zero_forbidden_terms": len(found_forbidden) == 0,
        "gate3_zero_raw_latex": len(raw_latex) == 0,
        "gate4_13_components": all(f"องค์ประกอบที่ {i}" in text for i in range(2, 14)) and ("cover-page" in text),
        "gate4_case_studies (>=3)": len(re.findall(r"กรณีศึกษาที่", text)) >= 3,
        "gate4_ohec_depth (>=150KB HTML)": size_kb >= 150.0,
        "gate4_dual_dataset_app_link": ("Dual-Dataset" in text or "โหมด 1" in text or "Drvitpd" in text),
    }
    passed = sum(1 for v in checks.values() if v)
    print(f"=== INDEPENDENT PEER-REVIEW AUDIT REPORT: {os.path.basename(html_path)} ===")
    print(f"File Size: {size_kb:.1f} KB | Evidence Tags: {len(ev_tags)} | Forbidden Terms: {found_forbidden}")
    for k, v in checks.items():
        print(f"  [{'PASS' if v else 'UPGRADE NEEDED'}] {k}")
    print(f"Overall Readiness Score: {passed}/{len(checks)}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 independent_audit_ch.py <chapter.html>")
        sys.exit(1)
    run_independent_audit(sys.argv[1])
