---

name: pdf
description: Use this skill whenever the user wants to work with PDF files. This includes reading, extracting text or tables, inspecting metadata, merging, splitting, reordering, rotating, extracting pages or images, adding watermarks, creating PDFs, encrypting or decrypting PDFs.

---


# General Workflow

For every PDF task:

1. Understand what the user wants to accomplish.
2. Identify the input PDF files.
3. Determine whether the user specified individual files, a folder, or a group of files.
4. Inspect the relevant files when necessary.
5. Select an appropriate PDF library or command-line tool.
6. Adapt the implementation to the actual inputs.
7. Perform the requested operation.
8. Validate the resulting PDF.
9. Clearly report what was created, changed, or could not be processed.

Do not blindly copy an example from this skill.

---

# File Discovery

When the user specifies individual PDF files, use those files.

When the user specifies a folder, dynamically discover the PDFs.

For example:

```python
from pathlib import Path

folder = Path("reports")
pdf_files = sorted(folder.glob("*.pdf"))
```

The folder name above is only an example.

If the user asks for PDFs in subfolders as well:

```python
pdf_files = sorted(folder.rglob("*.pdf"))
```

Do not use recursive discovery unless the user requests it or it is clearly necessary.

When processing a collection of PDFs:

* Do not assume a fixed number of files.
* Do not hard-code filenames from examples.
* Handle filenames containing spaces.
* Preserve the user's requested ordering.
* Avoid accidentally processing previously generated output files.
* Do not overwrite source files unless explicitly requested.

---

# Choosing the PDF Tool

Use the simplest reliable tool for the requested operation.

## Prefer `pypdf` for

* Reading PDFs
* Basic text extraction
* Merging PDFs
* Splitting PDFs
* Reordering pages
* Rotating pages
* Removing pages
* Extracting selected pages
* Basic metadata
* Encryption/decryption

---

# Reading a PDF

Use `pypdf` to inspect a PDF.

```python
from pypdf import PdfReader

reader = PdfReader("document.pdf")

print("Pages:", len(reader.pages))
```

The filename is an example only.

If the actual PDF is supplied by the user, use its real path.

---

# Extracting Text

For text-based PDFs:

```python
from pypdf import PdfReader

reader = PdfReader("document.pdf")

for page_number, page in enumerate(reader.pages, start=1):
    text = page.extract_text()

    print(f"--- Page {page_number} ---")
    print(text)
```

---

# Extracting Tables

When the user asks for tables from a PDF:

1. Determine whether the PDF contains real text or scanned images.
2. Use an appropriate PDF/table extraction tool.
3. Preserve rows and columns as accurately as possible.
4. Verify extracted data against the PDF when accuracy matters.

Do not assume that `pypdf.extract_text()` will preserve table structure.

Plain text extraction can destroy columns and row relationships.

---

# Inspecting Metadata

```python
from pypdf import PdfReader

reader = PdfReader("document.pdf")
metadata = reader.metadata

print("Title:", metadata.title)
print("Author:", metadata.author)
print("Subject:", metadata.subject)
print("Creator:", metadata.creator)
```

Metadata fields may be missing.

Do not assume that every PDF contains complete metadata.

---

# Merging PDFs

When merging PDFs, dynamically determine the files.

Example:

```python
from pathlib import Path
from pypdf import PdfReader, PdfWriter

folder = Path("reports")
pdf_files = sorted(folder.glob("*.pdf"))

writer = PdfWriter()

for pdf_file in pdf_files:
    reader = PdfReader(pdf_file)

    for page in reader.pages:
        writer.add_page(page)

output_file = folder / "merged.pdf"

with open(output_file, "wb") as output:
    writer.write(output)
```

This is an example of the technique.

If the user specifies the order, follow that order.

For example, if the user says:

```text
cover.pdf
chapter-1.pdf
chapter-2.pdf
appendix.pdf
```

merge them in exactly that order.

Do not rely on alphabetical order when the user has explicitly specified an order.

---

# Splitting a PDF

To create one PDF per page:

```python
from pathlib import Path
from pypdf import PdfReader, PdfWriter

input_file = Path("document.pdf")
output_folder = Path("split_pages")

output_folder.mkdir(exist_ok=True)

reader = PdfReader(input_file)

for page_number, page in enumerate(reader.pages, start=1):
    writer = PdfWriter()
    writer.add_page(page)

    output_file = output_folder / f"page_{page_number}.pdf"

    with open(output_file, "wb") as output:
        writer.write(output)
```

If the user requests a specific range, only split the requested pages.

---

# Extracting Selected Pages

Create a new PDF containing selected pages.

```python
from pypdf import PdfReader, PdfWriter

reader = PdfReader("document.pdf")
writer = PdfWriter()

# Example only
requested_pages = [2, 5, 7]

for page_number in requested_pages:
    writer.add_page(reader.pages[page_number - 1])

with open("selected_pages.pdf", "wb") as output:
    writer.write(output)
```

Important:

Users normally describe pages using **1-based numbering**.

Python lists use **0-based indexing**.

Always convert appropriately.

---

# Removing Pages

Create a new PDF containing all pages except the requested pages.

```python
from pypdf import PdfReader, PdfWriter

reader = PdfReader("document.pdf")
writer = PdfWriter()

# Example only
pages_to_remove = {2, 5}

for page_number, page in enumerate(reader.pages, start=1):
    if page_number not in pages_to_remove:
        writer.add_page(page)

with open("modified.pdf", "wb") as output:
    writer.write(output)
```

Unless the user explicitly requests in-place modification, preserve the original PDF.

---

# Reordering Pages

Create a new PDF using the requested page order.

```python
from pypdf import PdfReader, PdfWriter

reader = PdfReader("document.pdf")
writer = PdfWriter()

# Example only
page_order = [3, 1, 2, 4]

for page_number in page_order:
    writer.add_page(reader.pages[page_number - 1])

with open("reordered.pdf", "wb") as output:
    writer.write(output)
```

Interpret page numbers according to the user's normal 1-based numbering.

---

# Rotating Pages

For a PDF where every page needs rotation:

```python
from pypdf import PdfReader, PdfWriter

reader = PdfReader("document.pdf")
writer = PdfWriter()

for page in reader.pages:
    page.rotate(90)
    writer.add_page(page)

with open("rotated.pdf", "wb") as output:
    writer.write(output)
```

If only specific pages need rotation, modify only those pages.

Do not rotate every page when the user asks for only one or a few pages.

---

# Extracting Images

When the user asks to extract images from a PDF:

1. Inspect each page.
2. Identify embedded image objects.
3. Extract the images where possible.
4. Preserve the original image format when practical.
5. Give extracted files meaningful names.
6. Avoid assuming every page contains an image.

Do not treat screenshots or scanned pages as embedded images without checking the PDF structure.

For scanned PDFs, rendering pages and processing the rendered images may be more appropriate.

---

# Adding a Watermark

When adding a watermark:

1. Determine whether it is text or an image.
2. Determine its position, size, rotation, and transparency requirements.
3. Create or load the watermark.
4. Apply it to the requested pages.
5. Preserve the original unless the user explicitly requests replacement.

A typical `pypdf` approach is to create a watermark PDF and merge it onto the target pages:

```python
for page in reader.pages:
    page.merge_page(watermark_page)
    writer.add_page(page)
```

The exact implementation depends on the watermark requirements.

Do not assume that every watermark should be centered or applied to every page.

---

# Encrypting a PDF

For password protection:

```python
from pypdf import PdfReader, PdfWriter

reader = PdfReader("document.pdf")
writer = PdfWriter()

for page in reader.pages:
    writer.add_page(page)

writer.encrypt("password")

with open("protected.pdf", "wb") as output:
    writer.write(output)
```

Never expose passwords unnecessarily in logs or output.

Do not invent a password.

If the user has not provided one and a password is required, ask the user for it.

---

# Decrypting a PDF

If the user provides the password:

```python
from pypdf import PdfReader

reader = PdfReader("protected.pdf")

if reader.is_encrypted:
    reader.decrypt("password")
```

Do not attempt to bypass, crack, or guess PDF passwords.

---

# Error Handling

If a PDF cannot be processed:

1. Identify the likely cause.
2. Do not silently ignore the problem.
3. Try a reasonable alternative when available.
4. Tell the user which file or operation failed.
5. Do not claim completion if the requested result was not successfully produced.

Common problems include:

* Corrupted PDF
* Password-protected PDF
* Scanned PDF
* Unsupported PDF structure
* Missing files
* Invalid page numbers
* Missing form fields
* Insufficient permissions
* Output file conflicts

---

# Important Rules

### 1. Examples are not fixed inputs

This:

```python
["doc1.pdf", "doc2.pdf", "doc3.pdf"]
```

is an example.

It does **not** mean "always process exactly three PDFs."

### 2. Discover actual files

If the user gives you a folder, inspect that folder.

### 3. Respect user ordering

If the user specifies an order, preserve it.

### 4. Preserve originals

Do not modify the source PDF unless the user explicitly asks for in-place modification.

### 5. Adapt to the environment

Use paths and commands appropriate for the user's environment.

### 6. Use the appropriate tool

Do not use `pypdf` for operations it cannot reliably perform.

### 7. Validate the result

Do not simply assume that writing the output file means the operation succeeded.

### 8. Be transparent

If an operation could not be completed, explain what failed instead of pretending it worked.

---

## Core Principle

**The skill provides knowledge and examples. The user's request provides the actual inputs.**

Claude should combine both and dynamically construct the appropriate solution.
