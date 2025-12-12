import fitz

pdf = fitz.open("test.pdf")
page = pdf[0]

rect = fitz.Rect(20, 20, 300, 300)

page.draw_rect(
    rect,
    color=(1, 0, 0),
    fill=(1, 0, 0),
    width=10,
    overlay=True
)

pdf.save("debug.pdf", incremental=False, garbage=4)
pdf.close()
