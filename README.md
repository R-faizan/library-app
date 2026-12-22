# Library Book Manager (CSC418 Terminal) - Rai Faizan Qasim, FA23-BSE-154
frontend (nginx) -> backend (Flask API) -> database (MySQL)

## A. Docker Compose
    cp .env.example .env        
    docker compose up -d --build
    docker compose ps           # screenshot; app at http://localhost:8080

## B. CI/CD
Add GitHub repo secrets DOCKERHUB_USERNAME and DOCKERHUB_TOKEN, push to main,
screenshot the Actions run (build, test, push, deploy).

## C. Kubernetes (Docker Desktop > Settings > Kubernetes > Enable)
    docker compose push         # after docker login
    # username already set in k8s/app.yaml
    kubectl apply -f k8s/app.yaml
    kubectl get pods            # wait for Running and Ready, screenshot
    kubectl get svc             # screenshot
    kubectl port-forward --address 0.0.0.0 svc/frontend 8081:80
Open http://<laptop-IP>:8081 (IP from ipconfig) and screenshot.

## D. Selenium
    pip install -r tests/requirements.txt
    python tests/selenium_test.py http://localhost:8080
