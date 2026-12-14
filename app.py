from http.server import BaseHTTPRequestHandler, HTTPServer

PORT = 8000

HTML_CONTENT = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Bahrie Veseli | Personal Portfolio</title>

   <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            scroll-behavior: smooth;
        }

        body {
            font-family: Arial, sans-serif;
            background-color: #0f172a;
            color: #f1f5f9;
            line-height: 1.6;
        }

        a {
            text-decoration: none;
            color: inherit;
        }

        nav {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 20px 8%;
            background-color: #111c32;
            position: sticky;
            top: 0;
            z-index: 100;
            border-bottom: 1px solid #1e293b;
        }

        .logo {
            font-size: 24px;
            font-weight: bold;
            color: #10b981;
            display: flex;
            align-items: center;
            gap: 10px;
        }

        .badge {
            background-color: #10b981;
            color: #0f172a;
            font-size: 12px;
            font-weight: bold;
            padding: 2px 8px;
            border-radius: 12px;
        }

        nav ul {
            display: flex;
            list-style: none;
            gap: 25px;
        }

        nav ul a:hover {
            color: #10b981;
        }

        .hero {
            min-height: 85vh;
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 60px 10%;
            gap: 40px;
        }

        .hero-content {
            max-width: 650px;
        }

        .hero h1 {
            font-size: 52px;
            margin: 15px 0;
        }

        .hero h1 span {
            color: #10b981;
        }

        .hero p {
            color: #cbd5e1;
            font-size: 18px;
            margin-bottom: 25px;
        }

        .subtitle {
            color: #10b981;
            font-weight: bold;
        }

        .profile {
            width: 230px;
            height: 230px;
            border-radius: 50%;
            background: linear-gradient(135deg, #10b981, #0284c7);
            display: flex;
            justify-content: center;
            align-items: center;
            font-size: 75px;
            font-weight: bold;
            color: white;
            flex-shrink: 0;
            box-shadow: 0 0 40px #10b98144;
        }

        .btn {
            display: inline-block;
            padding: 12px 25px;
            background-color: #10b981;
            color: #0f172a;
            border-radius: 7px;
            font-weight: bold;
            transition: 0.3s;
        }

        .btn:hover {
            background-color: #059669;
            color: #ffffff;
            transform: translateY(-3px);
        }

        section {
            padding: 75px 10%;
        }

        .section-title {
            font-size: 32px;
            text-align: center;
            margin-bottom: 40px;
            color: #10b981;
        }

        .about {
            background-color: #17243b;
            text-align: center;
        }

        .about p {
            max-width: 800px;
            margin: auto;
            color: #cbd5e1;
            font-size: 17px;
        }

        .skills-container {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 25px;
        }

        .skill-card {
            background-color: #17243b;
            padding: 25px;
            border-radius: 12px;
            border: 1px solid #263750;
            transition: 0.3s;
        }

        .skill-card:hover {
            transform: translateY(-5px);
            border-color: #10b981;
        }

        .skill-card h3 {
            color: #10b981;
            margin-bottom: 15px;
        }

        .skill-card ul {
            list-style: none;
            color: #cbd5e1;
        }

        .skill-card li {
            padding: 5px 0;
        }

        .experience-card,
        .education-card {
            background-color: #17243b;
            padding: 25px;
            border-left: 4px solid #10b981;
            border-radius: 8px;
            margin-bottom: 20px;
        }

        .experience-card h3,
        .education-card h3 {
            color: #10b981;
            margin-bottom: 6px;
        }

        .role-meta {
            color: #94a3b8;
            font-size: 14px;
            margin-bottom: 12px;
        }

        .experience-card p,
        .education-card p {
            color: #cbd5e1;
        }

        .experience-card ul {
            margin-top: 12px;
            padding-left: 20px;
            color: #cbd5e1;
        }

        .experience-card li {
            margin-bottom: 6px;
        }

        .contact {
            text-align: center;
            background-color: #17243b;
        }

        .contact p {
            color: #cbd5e1;
            margin: 10px 0;
        }

        .contact a {
            color: #10b981;
        }

        footer {
            text-align: center;
            padding: 20px;
            background-color: #111c32;
            color: #94a3b8;
            border-top: 1px solid #1e293b;
        }

        @media (max-width: 768px) {
            nav {
                flex-direction: column;
                gap: 15px;
            }

            nav ul {
                flex-wrap: wrap;
                justify-content: center;
                gap: 15px;
            }

            .hero {
                flex-direction: column-reverse;
                text-align: center;
            }

            .hero h1 {
                font-size: 38px;
            }

            .skills-container {
                grid-template-columns: 1fr;
            }

            .profile {
                width: 170px;
                height: 170px;
                font-size: 55px;
            }
        }
    </style>
</head>

<body>

    <nav>
        <div class="logo">Bahrie.</div>

        <ul>
            <li><a href="#home">Home</a></li>
            <li><a href="#about">About</a></li>
            <li><a href="#internship">Internship</a></li>
            <li><a href="#skills">Skills</a></li>
            <li><a href="#education">Education</a></li>
            <li><a href="#contact">Contact</a></li>
        </ul>
    </nav>

    <section class="hero" id="home">
        <div class="hero-content">
            <p class="subtitle">DEVOPS INTERN & SOFTWARE ENGINEERING STUDENT</p>

            <h1>Hello, I'm <span>Bahrie Veseli</span></h1>

            <p>
                DevOps Intern focused on Linux system administration,
                containerization with Docker, cloud infrastructure on AWS,
                Git workflows, and task automation.
            </p>

            <a href="#internship" class="btn">View Internship</a>
        </div>

        <div class="profile">BV</div>
    </section>

    <section class="about" id="about">
        <h2 class="section-title">About Me</h2>

        <p>
            My name is Bahrie Veseli and I am from Vushtrri, Kosovo.
            I study Computer and Software Engineering at the
            University of Prishtina, Faculty of Electrical and
            Computer Engineering (FIEK).

            I am interested in software development, web technologies,
            cloud infrastructure, and automation.

            My goal is to continuously improve my technical skills
            and gain practical experience by working on different
            technology projects.
        </p>
    </section>

    <section id="internship">
        <h2 class="section-title">Internship Experience</h2>

        <div class="experience-card">
            <h3>DevOps Intern – ISA-Consulting</h3>
            <p class="role-meta">Infrastructure & DevOps Internship Program</p>
            <p>
                Hands-on work in Linux environments, version control workflows,
                containerization, and foundational cloud infrastructure.
            </p>
            <ul>
                <li>Practiced Linux administration, troubleshooting, Bash scripting, and static analysis with ShellCheck.</li>
                <li>Worked with Git branching, pull request reviews, rebasing, and merge conflict resolution.</li>
                <li>Containerized applications with Docker and explored AWS networking and static hosting.</li>
            </ul>
        </div>
    </section>

    <section id="skills">
        <h2 class="section-title">My Skills</h2>

        <div class="skills-container">
            <div class="skill-card">
                <h3>Programming & Web</h3>
                <ul>
                    <li>Java</li>
                    <li>Python</li>
                    <li>C++</li>
                    <li>HTML & CSS</li>
                    <li>JavaScript</li>
                    <li>PHP</li>
                    <li>React</li>
                    <li>Laravel</li>
                </ul>
            </div>

            <div class="skill-card">
                <h3>Cloud & DevOps</h3>
                <ul>
                    <li>AWS</li>
                    <li>Linux</li>
                    <li>Docker</li>
                    <li>Terraform</li>
                    <li>Git & GitHub</li>
                    <li>GitHub Actions</li>
                    <li>CI/CD</li>
                </ul>
            </div>

            <div class="skill-card">
                <h3>Databases & Tools</h3>
                <ul>
                    <li>SQL Server</li>
                    <li>PostgreSQL</li>
                    <li>Microsoft Word</li>
                    <li>Microsoft Excel</li>
                    <li>PowerPoint</li>
                </ul>
            </div>
        </div>
    </section>

    <section class="about" id="education">
        <h2 class="section-title">Education & Training</h2>

        <div class="education-card">
            <h3>University of Prishtina – FIEK</h3>
            <p>Computer and Software Engineering</p>
            <p>2023 – Present</p>
        </div>

        <div class="education-card">
            <h3>Cloud Computing & DevOps Training</h3>
            <p>KREN, FIEK, World Bank</p>
            <p>
                Training in AWS cloud services, Linux system
                administration, Git, GitHub, DevOps practices,
                and CI/CD using GitHub Actions.
            </p>
        </div>
    </section>

    <section class="contact" id="contact">
        <h2 class="section-title">Contact Me</h2>

        <p>Feel free to contact me or connect with me online.</p>

        <p>
            Email:
            <a href="mailto:bahrieveseli1@gmail.com">
                bahrieveseli1@gmail.com
            </a>
        </p>

        <p>
            GitHub:
            <a href="https://github.com/BahrieVeseli" target="_blank">
                github.com/BahrieVeseli
            </a>
        </p>

        <p>
            LinkedIn:
            <a href="https://www.linkedin.com/in/bahrie-veseli-1078aa283/"
               target="_blank">
                My LinkedIn Profile
            </a>
        </p>

        <p>Location: Vushtrri, Kosovo</p>
    </section>

    <footer>
        <p>
            &copy; <span id="year"></span> Bahrie Veseli.
            All Rights Reserved.
        </p>
        <p>Personal Portfolio Website</p>
    </footer>

    <script>
        document.getElementById("year").textContent =
            new Date().getFullYear();
    </script>

</body>
</html>"""


class PortfolioHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(HTML_CONTENT.encode("utf-8"))


if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", PORT), PortfolioHandler)
    print(f"Portfolio server running on http://0.0.0.0:{PORT}...")
    server.serve_forever()