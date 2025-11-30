# Deploying to Google Cloud Run

This guide explains how to deploy the German Tutor Agent to Google Cloud Run.

## Prerequisites
1.  **Google Cloud Project**: Create one at [console.cloud.google.com](https://console.cloud.google.com/).
2.  **gcloud CLI**: Install the [Google Cloud SDK](https://cloud.google.com/sdk/docs/install).
3.  **Billing Enabled**: Ensure billing is enabled for your project.

## Deployment Steps

### 1. Login to Google Cloud
Open your terminal and run:
```bash
gcloud auth login
gcloud config set project YOUR_PROJECT_ID
```

### 2. Enable Required Services
Enable the Cloud Run and Container Registry APIs:
```bash
gcloud services enable run.googleapis.com containerregistry.googleapis.com
```

### 3. Deploy
Run the following command to build and deploy your container. Replace `german-tutor-agent` with your desired service name.

```bash
gcloud run deploy german-tutor-agent --source . --region us-central1 --allow-unauthenticated --set-env-vars GOOGLE_API_KEY=your_actual_api_key_here
```

*   `--source .`: Builds the container from the current directory (using the Dockerfile).
*   `--allow-unauthenticated`: Makes the app accessible to the public.
*   `--set-env-vars`: Sets the API key environment variable. **Important**: Do not commit your API key to GitHub.

### 4. Access Your App
Once deployment is complete, the command will output a Service URL (e.g., `https://german-tutor-agent-xyz-uc.a.run.app`). Open this URL in your browser.

## Troubleshooting
-   **Build Failures**: Check the logs in the Cloud Console.
-   **500 Errors**: Ensure your `GOOGLE_API_KEY` is correct and has access to the Gemini API.
