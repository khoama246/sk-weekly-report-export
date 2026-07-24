import os
import re
from datetime import UTC, datetime

import openpyxl


class Constants:
    def __init__(self):
        self.path = r"docs\report_xlsx\skylark_report.xlsx"
        self.sheet_report = ["Booking", "Workcard", "Buddycom", "Máy Sub - Web"]
        self.sheet_issue = "Issues"
        self.sheet_other = "Other"
        self.template_report = r"docs\template.md"


constants = Constants()
wb = openpyxl.load_workbook(constants.path, data_only=True)


def main():
    sheets = wb.sheetnames
    content = f"""**Project Status Report [{datetime.now(tz=UTC).strftime("%Y-%m-%d")}]**

**1. Overview:**
"""
    for idx, sheet in enumerate(sheets):
        if sheet in constants.sheet_report:
            # Pass (idx + 1) so indexing starts at 1.1 instead of 1.0
            s = process_report_sheet(sheet=sheet, no=idx + 1)
            content += s
        elif sheet == constants.sheet_issue:
            s = process_sheet_issues(sheet=sheet)
            content += s
        else:
            continue

    content += """\n\n\n**3. Nhân sự có overload không?**\n\n- NONE\n"""
    s = process_sheet_other(sheet=constants.sheet_other)
    content += s

    with open(constants.template_report, "w", encoding="UTF-8") as file:
        file.write(content)

    os.startfile(constants.template_report)


def process_report_sheet(sheet: str, no: int) -> str:
    ws = wb[sheet]
    for row in ws.iter_rows(min_row=4, max_row=4, values_only=True):
        doing, next_plan, member, is_match_duedate = row
        match_duedate_txt = (
            "Đúng kế hoạch" if is_match_duedate else "Không đúng kế hoạch"
        )
        return f"""* **1.{no} Dự án: {sheet}**
  * **Công việc đang làm:**
{break_lines_text(doing)}
  * **Plan tiếp theo:**
{break_lines_text(next_plan)}
  * **Nhân sự:** {member}
  * **Tiến độ tổng thể:** {match_duedate_txt}

"""


def process_sheet_issues(sheet: str) -> str:
    ws = wb[sheet]
    has_issue = False
    issues_text = ""

    for row in ws.iter_rows(min_row=4, max_row=10, values_only=True):
        no, description, risk, action = row
        if None in row:
            continue
        has_issue = True
        issues_text += f"""* **Issue {no}:** {description if description else ""}
  * **Risk:** {risk}
  * **Action:** {action if action else "None"}
"""

    if has_issue:
        return f"""\n\n**2. Có vấn đề gì không?**\n\n{issues_text}"""
    else:
        return """\n\n**2. Có vấn đề gì không?**\n\n> - NONE\n"""


def process_sheet_other(sheet: str) -> str:
    ws = wb[sheet]
    for row in ws.iter_rows(min_row=4, max_row=10, values_only=True):
        if not row[0]:
            continue
        if "NONE" in str(row[0]).upper():
            description = "- NONE"
        else:
            description = break_lines_text(str(row[0]))

        return f"""\n\n**4. Other:**\n\n{description}\n"""

    return """\n\n**4. Other:**\n\n> - NONE\n"""


def break_lines_text(content: str) -> str:
    if not content:
        return "    * None"

    formatted_content = content.strip()
    if formatted_content.startswith(("-", "*")):
        formatted_content = formatted_content[1:].strip()

    formatted_content = f"    * {formatted_content}"

    formatted_content = re.sub(
        pattern=r"\n\s*[-*]\s*", repl="\n    * ", string=formatted_content
    )
    return formatted_content


if __name__ == "__main__":
    main()
