from PyPDF2 import PdfMerger, PdfReader

def merge_pdfs(files, output):
    merger = PdfMerger()
    for pdf in files:
        merger.append(pdf)
    merger.write(output)
    merger.close()

def split_pdf(file, start, end, output):
    reader = PdfReader(file)
    merger = PdfMerger()
    merger.append(file, pages=(start, end))
    merger.write(output)
    merger.close()

# Example usage
merge_pdfs(["a.pdf", "b.pdf"], "merged.pdf")
split_pdf("merged.pdf", 0, 2, "part.pdf")
