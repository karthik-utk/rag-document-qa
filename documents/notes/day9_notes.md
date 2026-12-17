# Day 9 – Dockerizing the RAG Application

## 1. What is Docker?
Docker is a platform used to package and run applications in isolated environments called containers.

## 2. Important Docker Concepts

- **Dockerfile:** Instructions used to build an image.
- **Docker Image:** A packaged application containing its dependencies.
- **Docker Container:** A running instance of a Docker image.
- **.dockerignore:** Specifies files excluded from the Docker build context.

## 3. Files Created

- `requirements.txt` – Lists Python dependencies.
- `.dockerignore` – Excludes unnecessary and sensitive files.
- `Dockerfile` – Defines the Docker image build instructions.

## 4. Docker Commands Used

```bash
docker --version
docker info
docker build -t syllabus-rag .
docker images
docker run --env-file .env -p 8000:8000 --name syllabus-rag-container syllabus-rag
```

## 5. Docker Security

- Excluded `.env` from the Docker image.
- Excluded `venv/`, `.git/`, and Python cache files.
- Passed the Gemini API key at container runtime.

## 6. Application Testing

Tested through Swagger UI at `/docs`.

**Test 1 – Answerable question:**
- Question: What are the course objectives of Computer Networks?
- Result: Successfully generated an answer using Gemini.
- Retrieval distance: 0.8254
- Source pages: 3, 4

**Test 2 – Unanswerable question:**
- Question: What is the internal assessment marks distribution for Machine Learning?
- Result: Correctly returned "I don't know based on this document."

## 7. Outcome

Successfully containerized and deployed the Syllabus RAG Assistant using Docker. Verified that both answerable and unanswerable questions work correctly inside the container.
