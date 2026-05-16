from pathlib import Path
from pypdf import PdfReader
from docx import Document


class ResumeLoader:

    def __init__(self, resume_folder="data/resumes"):
        """
        Constructor

        Purpose:
        Stores the resume folder path
        """

        self.resume_folder = Path(resume_folder)

    def load_resumes(self):
        """
        Main function to load all resumes

        Returns:
            list[dict]
        """

        resumes = []

        for file_path in self.resume_folder.iterdir():

           if file_path.is_file() and not file_path.name.startswith("~$"):

                file_extension = file_path.suffix.lower()

                try:

                    if file_extension == ".pdf":
                        text = self.load_pdf(file_path)

                    elif file_extension == ".docx":
                        text = self.load_docx(file_path)

                    elif file_extension == ".txt":
                        text = self.load_txt(file_path)

                    else:
                        print(f"Unsupported file skipped: {file_path.name}")
                        continue

                    resume_data = {
                        "file_name": file_path.name,
                        "file_path": str(file_path),
                        "content": text
                    }

                    resumes.append(resume_data)

                    print(f"Loaded: {file_path.name}")

                except Exception as e:
                    print(f"Error loading {file_path.name}: {e}")

        return resumes

    def load_pdf(self, file_path):
        """
        Extract text from PDF
        """

        reader = PdfReader(file_path)

        text = ""

        for page in reader.pages:
            extracted = page.extract_text()

            if extracted:
                text += extracted + "\n"

        return text.strip()

    def load_docx(self, file_path):
        """
        Extract text from DOCX
        """

        doc = Document(file_path)

        text = "\n".join(
            [paragraph.text for paragraph in doc.paragraphs]
        )

        return text.strip()

    def load_txt(self, file_path):
        """
        Extract text from TXT
        """

        with open(file_path, "r", encoding="utf-8") as file:
            text = file.read()

        return text.strip()