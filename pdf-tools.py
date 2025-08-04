import PyPDF2
try:


    def merge_pdfs(pdf_list, output):
        merger = PyPDF2.PdfMerger()
        for pdf in pdf_list:
            merger.append(pdf)
        with open(output, "wb") as f:
            merger.write(f)
        merger.close()
        print(f"✅ Merged PDFs into: {output}")

    def split_pdf(pdf_file, start, end, output):
        reader = PyPDF2.PdfReader(pdf_file)
        writer = PyPDF2.PdfWriter()

        for i in range(start-1, end):  # Pages are 0-indexed
            writer.add_page(reader.pages[i])

        with open(output, "wb") as f:
            writer.write(f)

        print(f"✅ Extracted pages {start}-{end} to: {output}")

    def rotate_pdf(pdf_file, output, rotation=90):
        reader = PyPDF2.PdfReader(pdf_file)
        writer = PyPDF2.PdfWriter()

        for page in reader.pages:
            page.rotate(rotation)
            writer.add_page(page)

        with open(output, "wb") as f:
            writer.write(f)
        print(f"✅ Rotated all pages by {rotation}°: {output}")

    def add_watermark(pdf_file, watermark_file, output):
        reader = PyPDF2.PdfReader(pdf_file)
        writer = PyPDF2.PdfWriter()
        watermark = PyPDF2.PdfReader(watermark_file).pages[0]

        for page in reader.pages:
            page.merge_page(watermark)
            writer.add_page(page)

        with open(output, "wb") as f:
            writer.write(f)
        print(f"✅ Watermark added: {output}")

    def extract_text(pdf_file):
        reader = PyPDF2.PdfReader(pdf_file)
        print("📄 Extracted Text:")
        for i, page in enumerate(reader.pages):
            text = page.extract_text()
            print(f"\n--- Page {i+1} ---\n{text}")


    # 🎯 MENU
    print("📂 PDF MASTER TOOL")
    print("1️⃣ Merge PDFs")
    print("2️⃣ Split PDF")
    print("3️⃣ Rotate PDF")
    print("4️⃣ Add Watermark")
    print("5️⃣ Extract Text")

    choice = int(input("👉 Choose an option (1-5): "))

    if choice == 1:
        files = input("📥 Enter PDF filenames separated by commas: ").split(",")
        merge_pdfs([f.strip() for f in files], "merged.pdf")

    elif choice == 2:
        file = input("📥 Enter PDF filename: ")
        start = int(input("📄 Start page: "))
        end = int(input("📄 End page: "))
        split_pdf(file, start, end, "split.pdf")

    elif choice == 3:
        file = input("📥 Enter PDF filename: ")
        rotation = int(input("↩ Enter rotation (90/180/270): "))
        rotate_pdf(file, "rotated.pdf", rotation)

    elif choice == 4:
        file = input("📥 Enter PDF filename: ")
        watermark = input("💧 Enter watermark PDF filename: ")
        add_watermark(file, watermark, "watermarked.pdf")

    elif choice == 5:
        file = input("📥 Enter PDF filename: ")
        extract_text(file)

    else:
        print("❌ Invalid choice!")


except Exception as e:
    print("Error",e)