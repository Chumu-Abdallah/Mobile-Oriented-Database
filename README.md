#Student Management Mobile #System (Phase 1)This is

 my student portal app. I built it with Python + Kivy + SQLite. It works offline on the phone. It is a demo for learning.What it can doLogin with reg number and passwordShow student profileShow assigned coursesShow coursework marksShow exam number and exam detailsShow results and gradesShow fee summary and payment historyCreate a local demo payment referenceMake exam permit and payment record PDFsDemo accountReg number: IA/BCS/2026/001Password: student123The demo data is just sample data. 

Real school data will replace it later.How to run on computerInstall Python 3.10 or 3.11.Create and activate virtual environment.Install: pip install -r requirements.txtRun: python main.pyThe database student_management.db will create itself in the project folder.
PDFs will save in generated_documents/.

Important to knowThis phase has no Django, no server, no cloud database.The payment reference from this app is NOT a real bank control number. It does not mean payment is done.Real payments need a real payment provider later.Exam permit and payment PDFs here are demo documents, not official school documents.Students can only view. 

There is no admin, lecturer or accountant page yet.Passwords are saved as PBKDF2 hashes, not plain text.No forgot password and no registration. The school should give accounts to students.Android APK (Buildozer)Buildozer works well on Linux/WSL, not on normal Windows:

Install Buildozer and Android build tools in Ubuntu.In this folder run buildozer init.Edit buildozer.spec:title = Student Management Systempackage.name = studentmanagementpackage.domain = org.examplesource.include_exts = py,kv,png,jpg,ttfrequirements = python3,kivy,reportlaborientation = portraitRun buildozer android debug.Install the APK on your phone.Test on computer first. Android PDF file access may need extra work before real use.