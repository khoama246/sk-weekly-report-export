from datetime import datetime
import os

import openpyxl
import re


class Constants:
    def __init__(self):
        self.path = r"docs\report_xlsx\skylark_report.xlsx"
        self.sheet_report = ["Booking", "Workcard", "Buddycom", "Máy Sub - Web"]
        self.sheet_issue = "Issues"
        self.sheet_other = "Other"
        self.template_report = r"docs\template.txt"


constants = Constants()
wb = openpyxl.load_workbook(constants.path, data_only=True)


def main():
    sheets = wb.sheetnames
    content = f"""[{datetime.now().strftime("%Y-%m-%d")}] Report project status:
        
1. Overview:"""
    for idx, sheet in enumerate(sheets):
        if sheet in constants.sheet_report:
            s = process_report_sheet(sheet=sheet, no=idx)
            content += s
        elif sheet == constants.sheet_issue:
            s = process_sheet_issues(sheet=sheet)
            content += s
        else:
            continue
    content += """\n3. Nhân sự có overload không? 
    - NONE"""
    s = process_sheet_other(sheet=constants.sheet_other)
    content += s
    with open(constants.template_report, "w", encoding="UTF-8") as file:
        file.write(content)

    os.startfile(constants.template_report)


def process_report_sheet(sheet: str, no=str) -> str:
    ws = wb[sheet]
    for row in ws.iter_rows(min_row=4, max_row=4, values_only=True):
        doing, next_plan, member, is_match_duedate = row
        match_dutedate_txt = (
            "Đúng kế hoạch" if is_match_duedate else "Không đúng kế hoạch"
        )
        return f"""\n        1.{no} Dự án: {sheet}
                - Công việc đang làm : {break_lines_text(doing)}
                - Plan tiếp theo : {break_lines_text(next_plan)}
                - Nhân sự : {break_lines_text(member)}
                - Tiến độ tổng thể: {break_lines_text(match_dutedate_txt)}
                """


def process_sheet_issues(sheet: str):
    ws = wb[sheet]
    has_issue = False
    for row in ws.iter_rows(min_row=4, max_row=10, values_only=True):
        no, desciption, risk, action = row
        if None in row:
            continue
        has_issue = True
        issues = f"""
        Issue {no}: {desciption if desciption else ""}
                - Risk: {risk}
                - Action: {action if action else "None"}"""

        return f"""\n2. Có vấn đề gì không?{issues}"""

    if not has_issue:
        return """\n2. Có vấn đề gì không? 
    - NONE"""


def process_sheet_other(sheet: str):
    ws = wb[sheet]
    for row in ws.iter_rows(min_row=4, max_row=10, values_only=True):
        desciption = "    - NONE" if "NONE" in str(row[0]) else break_lines_text(row[0])
        if desciption:
            return f"""\n4. Other: \n{desciption}"""


def break_lines_text(content: str) -> str:
    txt = re.sub(pattern=r"\n*-", repl="\n                   -", string=content)
    return txt


if __name__ == "__main__":
    main()
