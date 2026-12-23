
from pathlib import Path

from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Image,
    PageBreak
)
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import cm

from pypdf import PdfReader, PdfWriter


# Project folders
BASE = Path(__file__).parent
REPORTS = BASE / "reports"
SHOTS = BASE / "screenshots"

# PDF files
source_pdf = REPORTS / "AutoExpert_AI_Report.pdf"
evidence_pdf = REPORTS / "evidence_pages.pdf"
output_pdf = REPORTS / "AutoExpert_AI_Final.pdf"


# Screenshot titles and exact filenames
images = [
    (
        "A. Successful Inference - R01",
        "successful inference.png"
    ),
    (
        "B. Multiple Rule Activation - R01 and R02",
        " multiple rules png.png"
    ),
    (
        "C. Consistency Checking",
        "consistency check png.png"
    ),
    (
        "D. Automated Tests - 15 Passed",
        "test passed png.png"
    ),
    (
        "E. Project Structure",
        "project structure png.png"
    ),
    (
        "F. GitHub Repository",
        "github repository.png"
    ),
]


def main():

    # Check required folders and original PDF
    if not REPORTS.exists():
        raise FileNotFoundError(f"Reports folder not found: {REPORTS}")

    if not SHOTS.exists():
        raise FileNotFoundError(f"Screenshots folder not found: {SHOTS}")

    if not source_pdf.exists():
        raise FileNotFoundError(
            f"Original report not found: {source_pdf}"
        )

    styles = getSampleStyleSheet()
    story = []

    # Create evidence PDF
    doc = SimpleDocTemplate(
        str(evidence_pdf),
        pagesize=A4,
        rightMargin=1.5 * cm,
        leftMargin=1.5 * cm,
        topMargin=1.5 * cm,
        bottomMargin=1.5 * cm,
    )

    for index, (heading, filename) in enumerate(images):

        image_path = SHOTS / filename

        if not image_path.exists():
            raise FileNotFoundError(
                f"Image not found: {image_path}"
            )

        if index > 0:
            story.append(PageBreak())

        story.append(
            Paragraph(heading, styles["Heading1"])
        )

        story.append(Spacer(1, 0.5 * cm))

        img = Image(str(image_path))
        img._restrictSize(18 * cm, 23 * cm)

        story.append(img)

    doc.build(story)

    # Merge original report and evidence pages
    writer = PdfWriter()

    original_reader = PdfReader(str(source_pdf))
    evidence_reader = PdfReader(str(evidence_pdf))

    for page in original_reader.pages:
        writer.add_page(page)

    for page in evidence_reader.pages:
        writer.add_page(page)

    with output_pdf.open("wb") as file:
        writer.write(file)

    # Display results
    final_reader = PdfReader(str(output_pdf))

    print("\nSUCCESS!")
    print("-----------------------------")
    print(f"Original pages: {len(original_reader.pages)}")
    print(f"Evidence pages: {len(evidence_reader.pages)}")
    print(f"Final pages: {len(final_reader.pages)}")
    print(f"\nFinal report created:\n{output_pdf}")


if __name__ == "__main__":
    main()
