# The Cloud Resume Challenge: Vultr Community

This repository contains the complete source code, multi-stage Dockerfiles for both the frontend and backend, automated tests, and GitHub Actions CI/CD pipeline for a live cloud resume website hosted on Vultr. Both minimal container images are stored in Vultr Container Registry (VCR) and served over HTTPS with Nginx and Let's Encrypt.

## Architecture Overview

1. **Frontend Container**: A multi-stage `nginx:1.27-alpine` image (`frontend/Dockerfile`) that serves `index.html`, supports an in-browser profile photo upload/preview option (defaulting to `zulakr_image.jpeg`), includes PDF download buttons, and proxies `/api/` requests to the backend container.
2. **Backend API Container**: A multi-stage `python:3.12-alpine` image (`backend/Dockerfile`) running FastAPI as a non-root user with a persistent SQLite database volume for the visitor counter.
3. **Host Nginx & HTTPS**: Host Nginx (`nginx/resume.conf`) terminates TLS using Certbot (Let's Encrypt) and forwards traffic to the frontend container on `127.0.0.1:8080`.
4. **Automated Tests**: Pytest tests (`backend/test_app.py`) validate the health endpoint, JSON response schema, and counter increment logic.
5. **Vultr Container Registry & CI/CD**: GitHub Actions (`.github/workflows/deploy.yml`) runs tests, builds and pushes both images to VCR, and deploys updates to your Vultr instance over SSH.

## Repository Structure

```text
cloud-resume/
├── frontend/
│   ├── index.html          # Resume UI, photo uploader, and visitor counter
│   ├── nginx.conf          # Container Nginx config (/api/ -> http://api:8000)
│   ├── Dockerfile          # Minimal Multi-stage Nginx Alpine Dockerfile
│   └── .dockerignore       # Excluded files for frontend image build
├── backend/
│   ├── app.py              # FastAPI visitor counter API
│   ├── test_app.py         # Pytest unit and API tests
│   ├── requirements.txt    # Python dependencies
│   ├── Dockerfile          # Minimal multi-stage Python Alpine Dockerfile
│   └── .dockerignore       # Excluded files for backend image build
├── nginx/
│   └── resume.conf         # Host Nginx reverse proxy for Certbot HTTPS
├── .github/
│   └── workflows/
│       └── deploy.yml      # Test, VCR push (both images), and deploy pipeline
├── docker-compose.yml      # Runs frontend and api containers from VCR
├── setup.sh                # Initial Vultr server setup script
├── .env.example            # Example environment variables (no secrets)
└── .gitignore              # Ignored files and local artifacts
```

## Deploy on Vultr

1. Connect to your Vultr Ubuntu 24.04 instance over SSH and clone this repository into `/var/www/cloud-resume`.

   ```console
   $ sudo git clone https://github.com/<your-username>/<your-repo>.git /var/www/cloud-resume
   $ cd /var/www/cloud-resume
   ```

2. Place `zulakr_image.jpeg` and `zulkar_CV (1).pdf` in `frontend/` before pushing so they are bundled into the frontend image (users can also preview/change the profile image directly from the page UI).

3. Update `server_name` in `nginx/resume.conf` with your domain name.

4. Create `.env` from `.env.example` and set your VCR image URIs.

   ```console
   $ cp .env.example .env
   ```

5. Run the setup script to install Nginx, Certbot, and Docker.

   ```console
   $ chmod +x setup.sh
   $ sudo ./setup.sh
   ```

6. Log in to VCR, pull both images, and start the stack.

   ```console
   $ docker login <your-vcr-region>.vultrcr.com
   $ docker compose pull && docker compose up -d
   ```

7. Enable HTTPS with Certbot.

   ```console
   $ sudo certbot --nginx -d your-domain.example
   ```

8. Verify the live visitor counter API.

   ```console
   $ curl https://your-domain.example/api/visits
   ```

   Expected output:

   ```json
   {"visits":1}
   ```

## Configure GitHub Actions Secrets

Add these secrets under **Settings > Secrets and variables > Actions**:

- `VCR_REGISTRY`: Registry hostname (for example, `ewr.vultrcr.com`).
- `VCR_API_REPOSITORY`: Backend image repository (for example, `my-registry/resume-visitor-api`).
- `VCR_FRONTEND_REPOSITORY`: Frontend image repository (for example, `my-registry/resume-frontend`).
- `VCR_USERNAME`: VCR robot account username.
- `VCR_PASSWORD`: VCR robot account password or token.
- `SSH_HOST`: Public IP address or hostname of your Vultr instance.
- `SSH_USER`: SSH username for deployment.
- `SSH_KEY`: Private SSH key matching `~/.ssh/authorized_keys` on the server.
