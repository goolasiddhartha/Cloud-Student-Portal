# Cloud Student Portal – Cloud Technologies Lab 9

A lightweight academic mini-project demonstrating a responsive HTML/CSS/JavaScript frontend, a Python Flask REST API, SQLite persistence, Gunicorn, GitHub and AWS EC2 deployment. Use fictional student information only.

## What it demonstrates

1. Student registration and student records backed by SQLite.
2. A calculator whose arithmetic is performed by Flask.
3. A Flask application deployed to an Ubuntu 24.04 LTS Amazon EC2 instance.
4. A JSON REST API, including a browser-based API tester.

The interface uses vanilla JavaScript and same-origin relative URLs. It has no paid API or third-party JavaScript dependency.

## Project structure

```text
cloud-student-portal/
├── app.py                         # Simple compatibility entry point
├── backend/
│   ├── __init__.py
│   ├── app.py                     # Flask app factory and production app
│   ├── config.py
│   ├── database.py                # SQLite connection and initialization
│   ├── data/.gitkeep              # Local database is created here
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── page_routes.py
│   │   ├── student_routes.py
│   │   ├── calculator_routes.py
│   │   └── health_routes.py
│   └── services/
│       ├── __init__.py
│       ├── student_service.py
│       └── calculator_service.py
├── frontend/
│   ├── index.html
│   ├── register.html
│   ├── students.html
│   ├── calculator.html
│   ├── api.html
│   ├── css/style.css
│   ├── js/
│   │   ├── main.js
│   │   ├── register.js
│   │   ├── students.js
│   │   ├── calculator.js
│   │   └── api.js
│   └── assets/images/.gitkeep
├── tests/
│   ├── test_students.py
│   └── test_calculator.py
├── deployment/
│   └── aws/
│       ├── setup.sh
│       ├── nginx.conf
│       └── student-portal.service
├── screenshots/.gitkeep
├── requirements.txt
├── .gitignore
└── README.md
```

The `students` table is initialized automatically when the Flask application is created or imported by Gunicorn. It contains `id`, `name`, `reg_no`, `email` and `course`; registration numbers are unique. SQL inserts use placeholders. The local default database is `backend/data/students.db`; set `DATABASE_PATH` to choose another file.

## Local installation and execution (Windows)

Install Python 3.10+ and Git. During Python setup, select **Add Python to PATH**. Open Command Prompt or the VS Code terminal in the project directory:

```bat
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
set SECRET_KEY=use-a-long-random-value-for-local-work
python -m backend.app
```

Open <http://127.0.0.1:5000>. To stop the server, press `Ctrl+C`; exit the virtual environment with `deactivate`.

The root `app.py` is also available for compatibility (`python app.py`). Production uses `backend.app:app`. Debug mode is off in both run modes. For a test run without a terminal secret, a development fallback is configured; the EC2 setup script creates a random production `SECRET_KEY`.

Run the automated tests from the project root (with `.venv` active):

```bat
python -m unittest discover -s tests -v
```

## Application pages

| Page | URL |
|---|---|
| Dashboard | `/` |
| Student registration | `/register` |
| Student records | `/students` |
| Calculator | `/calculator` |
| Interactive REST API tester | `/api` |

The four modules are linked from the dashboard. Registration sends JSON to Flask, records load from the API, and calculator operations run on the server.

## REST API reference

Use the local base URL `http://127.0.0.1:5000`, your EC2 public IP over HTTP, or your HTTPS domain after configuring TLS.

| Method | Endpoint | Purpose | Status |
|---|---|---|---|
| `GET` | `/api/students` | Return all student records as a JSON array | `200` |
| `POST` | `/api/students` | Validate and register a student | `201`; `400` invalid; `409` duplicate |
| `POST` | `/api/calculate` | Calculate using `a`, `b`, and `operation` | `200`; `400` invalid |
| `GET` | `/health` | Service health check | `200` |

Unexpected server errors return `500`; API error responses contain an `error` field. Student POST fields are non-empty strings: `name`, `reg_no`, `email`, and `course`.

Example student creation:

```http
POST /api/students
Content-Type: application/json
```

```json
{
  "name": "Demo Student",
  "reg_no": "DEMO001",
  "email": "demo@example.com",
  "course": "AIML"
}
```

Example calculation:

```http
POST /api/calculate
Content-Type: application/json
```

```json
{
  "a": 12,
  "b": 4,
  "operation": "multiply"
}
```

Expected response: `200 OK`, `{"result": 48}`. Supported operation values: `add`, `subtract`, `multiply`, `divide`. Division by zero, non-finite numbers, missing values, invalid JSON and unsupported operations return `400`.

### Postman walkthrough

1. Start the local app or deploy it to EC2.
2. In Postman create an environment variable `baseUrl`, set to `http://127.0.0.1:5000`, `http://EC2-PUBLIC-IP`, or your deployed `https://portal.example.com` address.
3. To list records, send `GET {{baseUrl}}/api/students`.
4. To create a student, send `POST {{baseUrl}}/api/students`, then choose **Body → raw → JSON** and paste the student example above. Expect `201 Created`.
5. Send the same registration number again to verify `409 Conflict`. Remove a required field or use an invalid email to verify `400 Bad Request`.
6. To calculate, send `POST {{baseUrl}}/api/calculate` with the calculation example. Try all four operations; try division with `b: 0` to see the validation response.
7. Check `GET {{baseUrl}}/health` for `200 OK` and `{"status":"ok"}`.

The `/api` page provides the same requests in a browser: choose an endpoint, edit the example JSON if needed, click **Send request**, and inspect the actual status and response body.

### Fictional sample records

These are fictional demonstration records. Use a different unique registration number for each POST:

| Name | Registration number | Email | Course |
|---|---|---|---|
| Maya Chen | CTL9-2026-001 | maya.chen@example.edu | Cloud Computing |
| Leo Martin | CTL9-2026-002 | leo.martin@example.edu | Software Engineering |
| Aisha Patel | CTL9-2026-003 | aisha.patel@example.edu | Information Systems |

## GitHub upload instructions

1. On GitHub, create a repository named `cloud-student-portal` (or another suitable name). Do not initialize a second README or `.gitignore`.
2. In VS Code, open the project folder. Use **Terminal → New Terminal** and run:

   ```bat
   git init
   git add app.py backend frontend tests screenshots deployment requirements.txt .gitignore README.md
   git commit -m "Build Cloud Student Portal Lab 9"
   git branch -M main
   git remote add origin https://github.com/YOUR-USERNAME/cloud-student-portal.git
   git push -u origin main
   ```

3. Replace `YOUR-USERNAME` with your GitHub account name and use the exact repository URL from GitHub. Authenticate with GitHub's browser flow if prompted.
4. For an existing Git repository, skip `git init`; inspect `git remote -v` and avoid adding a duplicate `origin`.

`.gitignore` excludes virtual environments, caches, SQLite files and local secrets. Never commit student information, `.env`, or secret values.

## AWS EC2 deployment (Ubuntu 24.04 LTS)

The production layout is one EC2 instance: browser → Nginx on ports 80/443 → Gunicorn on `127.0.0.1:8000` → Flask → SQLite on the instance's EBS root volume. Port 8000 is not exposed publicly. The files in `deployment/aws/` install and configure the service. No RDS, load balancer, paid API, or other application service is required.

### Cost and safety notes

AWS charges depend on region, instance type, storage, public IPv4, and data transfer. A small burstable instance such as `t3.micro` is suitable for a lab demo, but check current EC2, EBS and public IPv4 prices in your chosen region before launching. Free Tier eligibility and limits change and are not guaranteed. A stopped instance may still incur EBS storage and public IPv4 charges. Use a budget alert if useful, and check the Billing page.

Keep SSH (TCP 22) restricted to **My IP**. Do not add a public inbound rule for port 8000. Use fictional student records. SQLite is on the instance disk; make a backup before terminating the instance if you need to keep records. This is a learning deployment, not a highly available production architecture.

### 1. Create an Ubuntu EC2 instance

1. Sign in to the AWS Console, open **EC2**, and choose a region near you.
2. Choose **Launch instance** and enter a name such as `cloud-student-portal`.
3. Select the official **Ubuntu Server 24.04 LTS** AMI.
4. Choose a small instance, for example `t3.micro`, after checking its regional price and your account's eligibility.
5. Create or select an SSH key pair. Choose `.pem`, download it, and keep it private; AWS cannot provide the private key again.
6. Configure a small `gp3` root volume (8 GiB is sufficient for this project; check current storage charges).
7. Create a security group with these inbound rules:

   | Type | Port | Source |
   |---|---:|---|
   | SSH | 22 | My IP (your current public IP only) |
   | HTTP | 80 | `0.0.0.0/0` and, if using IPv6, `::/0` |
   | HTTPS | 443 | `0.0.0.0/0` and, if using IPv6, `::/0` |

   You can initially add HTTP and add HTTPS before requesting a certificate. Do not expose port 8000. Leave outbound access enabled so Ubuntu can install packages and fetch the public repository.
8. Launch the instance. In the EC2 instance details, wait for **Running** and both status checks to pass. Copy its **Public IPv4 address**.

### 2. Connect over SSH

From Windows PowerShell, in the folder containing your downloaded key:

```powershell
ssh -i .\student-portal-key.pem ubuntu@EC2-PUBLIC-IP
```

Replace the key filename and IP. On macOS/Linux, first run `chmod 400 student-portal-key.pem`, then use the same `ssh -i ... ubuntu@...` form. If SSH times out, check that the instance is running, the public IP is current, and the security group's port 22 source matches your current IP. Never share the private key.

### 3. Clone the GitHub project

Push this project to GitHub using the instructions above. For a public lab repository, connect to the instance and run:

```bash
sudo apt update
sudo apt install -y git
sudo mkdir -p /opt/cloud-student-portal
sudo chown ubuntu:ubuntu /opt/cloud-student-portal
git clone https://github.com/YOUR-USERNAME/cloud-student-portal.git /opt/cloud-student-portal
cd /opt/cloud-student-portal
```

Use the exact HTTPS clone URL shown by GitHub. For a private repository, configure a repository-scoped read-only deploy key before cloning; do not paste a personal access token into a shell command or commit credentials.

### 4. Install and start the application

From the project directory on EC2:

```bash
sudo bash deployment/aws/setup.sh
```

The script installs Python virtual-environment support, Nginx, Certbot and required system packages; creates a restricted `studentportal` system user; installs Python requirements into `.venv`; generates a random secret in `/etc/student-portal/student-portal.env`; installs the Nginx site and systemd unit; and enables/restarts the services.

Check service health:

```bash
sudo systemctl status student-portal nginx --no-pager
sudo journalctl -u student-portal -n 50 --no-pager
curl http://127.0.0.1/health
```

The health endpoint should return `{"status":"ok"}`. From your computer, open `http://EC2-PUBLIC-IP`. The HTML frontend, calculator, registration form, records and REST API are served by the same Flask application through Nginx.

To publish later GitHub changes:

```bash
sudo -u studentportal git -C /opt/cloud-student-portal pull --ff-only
sudo -u studentportal /opt/cloud-student-portal/.venv/bin/pip install -r /opt/cloud-student-portal/requirements.txt
sudo systemctl restart student-portal
sudo systemctl status student-portal --no-pager
```

### 5. Configure HTTPS (optional domain required)

Let's Encrypt provides certificates without a certificate fee, but you need a domain name you control; domain registration may cost money. A raw EC2 IP address cannot be used to obtain a standard Let's Encrypt certificate. For a stable IP, an Elastic IP may be used, but AWS public IPv4 pricing applies; otherwise update DNS if the public IP changes.

1. At your domain's DNS provider, create an `A` record (for example `portal.example.com`) pointing to the EC2 public IPv4 address. Wait until DNS resolves to that address.
2. Confirm security group inbound rules allow TCP 80 and 443 from the internet.
3. On EC2, replace the Nginx placeholder server name with your domain and reload:

   ```bash
   sudo sed -i 's/server_name _;/server_name portal.example.com;/' /etc/nginx/sites-available/student-portal
   sudo nginx -t
   sudo systemctl reload nginx
   ```

   Replace `portal.example.com` with your own hostname.
4. Request the certificate and have Certbot configure the Nginx HTTPS redirect:

   ```bash
   sudo certbot --nginx --redirect -d portal.example.com
   ```

   Follow the prompts and provide a reachable email address. For more hostnames, add one `-d` option for each name whose DNS points to this instance.
5. Test renewal and open `https://portal.example.com`:

   ```bash
   sudo certbot renew --dry-run
   ```

Certbot installs an automatic renewal timer. If you have no domain, use HTTP for the lab and do not enter credentials or sensitive data on that demo site.

### 6. Test the cloud deployment

In Postman, set `baseUrl` to `http://EC2-PUBLIC-IP` or `https://portal.example.com` and follow the API examples above. Check `GET {{baseUrl}}/health`, `GET {{baseUrl}}/api/students`, a student `POST`, and a calculator `POST`. The browser API tester is available at `http://EC2-PUBLIC-IP/api` or `https://portal.example.com/api`.

### AWS resource cleanup

To stop future compute charges when finished:

1. Back up any SQLite data you want to keep. Stopping an instance preserves its EBS disk, but does not stop EBS storage charges and may not stop public IPv4 charges.
2. In **EC2 → Instances**, choose the lab instance and **Terminate instance** when you no longer need it. Termination is destructive. Confirm the root EBS volume is set to delete on termination, or delete that volume separately after verifying it contains no needed data.
3. Release any Elastic IP you allocated and no longer use; remove the DNS record if appropriate.
4. Delete extra EBS volumes or snapshots created for the lab if no longer needed. Check **EC2 → Volumes**, **Snapshots**, and the AWS Billing page for remaining resources.
5. Keep or securely delete your local private key file. Remove the GitHub deploy key if you configured one and no longer need it.

Terminating only the instance may not remove separately retained storage, snapshots, or an allocated address. Review current AWS billing after cleanup.

## Genuine screenshot checklist

Save screenshots you personally capture in the repository's `screenshots/` directory. Windows Snipping Tool (`Win` + `Shift` + `S`) or VS Code/browser screenshots work. Suggested filenames:

1. `01-project-structure.png` — expanded frontend/backend/tests structure in VS Code.
2. `02-frontend-source.png` — an HTML page and JavaScript source in VS Code.
3. `03-backend-source.png` — Flask app, route Blueprint and service code.
4. `04-local-server.png` — running local Flask/Gunicorn server terminal.
5. `05-home.png` — complete dashboard and four module cards.
6. `06-registration-form.png` — registration form before submission.
7. `07-registered-records.png` — records table with fictional sample records.
8. `08-calculator.png` — calculator inputs and returned result.
9. `09-github-repository.png` — repository page showing the uploaded source.
10. `10-aws-console-launch.png` — AWS Console launch summary showing Ubuntu 24.04, instance type and security group (hide account details).
11. `11-ec2-running.png` — running EC2 instance and passed status checks.
12. `12-ssh-deployment.png` — SSH terminal showing setup completion and `systemctl` status; hide private IPs if required by your course.
13. `13-cloud-https-page.png` — working hosted dashboard with HTTPS URL (or HTTP IP if no domain).
14. `14-api-get-postman.png` — genuine Postman GET response from the EC2-hosted service.
15. `15-api-post-error.png` — successful student POST and/or real duplicate `409`/invalid-input `400` response.

For **Experiment 1 (student registration hosted in the cloud)**, capture the EC2 instance/SSH deployment, registration form and registered records. For **Experiment 2 (cloud calculator)**, capture the AWS-hosted calculator with entered values and result. For **Experiment 3 (Flask cloud deployment)**, capture Ubuntu/EC2, systemd/Nginx running and the hosted HTTPS page. For **Experiment 4 (REST API)**, capture Postman GET, POST and an actual error response. You can use additional screenshots named `experiment-1-...` through `experiment-4-...` inside `screenshots/`.

Capture genuine pages and request results from your own running app. Do not edit or fabricate screenshots to imply a test or deployment that did not occur. Never expose secret values or real student data in screenshots.

## Troubleshooting

- **`python` is not recognized:** reinstall Python with **Add Python to PATH** enabled, then reopen the terminal; use `py` in place of `python` if necessary.
- **Flask/Gunicorn module missing:** activate `.venv` and run `python -m pip install -r requirements.txt`.
- **Port 5000 is busy:** stop the other local server, or launch locally on another port with `python -c "from backend.app import app; app.run(port=5001)"`.
- **Registration returns `409`:** choose a registration number that is not already in the database.
- **A local database needs resetting:** stop the app and delete `backend/data/students.db`; it will be recreated at next startup. This permanently deletes local records.
- **Postman returns `400`:** set the body type to raw JSON and confirm required values and supported operations. The calculator accepts finite numbers only and does not divide by zero.
- **SSH times out:** verify the instance public IPv4, running state and TCP 22 source rule; update the rule if your public IP changed.
- **The site is unreachable:** verify instance status checks, security group ports 80/443, Nginx service status and the instance public IP.
- **Nginx returns `502 Bad Gateway`:** inspect `sudo systemctl status student-portal`, `sudo journalctl -u student-portal -n 100 --no-pager`, and `sudo nginx -t`. Confirm Gunicorn binds to `127.0.0.1:8000`.
- **Systemd reports a permission or import error:** inspect `sudo systemctl cat student-portal`; verify the service user owns the checkout and `.venv`, and setup was run from `deployment/aws/setup.sh`.
- **SQLite reports read-only or permission errors:** check ownership with `ls -ld /opt/cloud-student-portal/backend/data`; rerun the setup script to restore service ownership. Do not make the database world-writable.
- **Certbot cannot verify the domain:** confirm the DNS A record points at this instance and inbound port 80 is reachable before requesting the certificate.
- **SSH key is rejected:** use the Ubuntu account name `ubuntu`, the matching `.pem` key pair and restrictive key file permissions.
- **AWS costs continue after shutdown:** stopped instances can retain billable EBS and public IPv4 resources. Terminate the instance and review/delete retained volumes, snapshots and Elastic IPs.
- **Database records are lost:** the SQLite file is on the EC2 EBS volume. Back it up before replacing the instance or deleting its root volume.
