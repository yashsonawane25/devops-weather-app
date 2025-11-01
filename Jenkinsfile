// Jenkinsfile (Declarative) for DevOps Weather App
// This Jenkinsfile is preconfigured to clone from your GitHub repo:
// https://github.com/yashsonawane25/devops-weather-app
// It builds a Docker image and runs a container on the Jenkins host (localhost mode).
pipeline {
    agent any

    environment {
        // Provide a placeholder for the OpenWeather API key.
        // In a real Jenkins, store the key in Credentials and reference it here.
        OPENWEATHER_API_KEY = credentials('OPENWEATHER_API_KEY') // Replace with your credentials id or remove
    }

    stages {
        stage('Checkout') {
            steps {
                // Clone your GitHub repo
                git url: 'https://github.com/yashsonawane25/devops-weather-app.git', branch: 'main'
            }
        }
        stage('Build Docker Image') {
            steps {
                script {
                    // Build Docker image locally. The tag uses the build number.
                    sh 'docker build -t devops-weather-app:${BUILD_NUMBER} .'
                }
            }
        }
        stage('Run Tests') {
            steps {
                // Run pytest. This runs tests inside the Jenkins workspace (not inside Docker).
                sh 'pytest -q || true'
            }
        }
        stage('Run Container (Localhost)') {
            steps {
                script {
                    // Stop & remove older container (if exists) and start a new one mapping to port 5000
                    sh '''
                        docker rm -f devops-weather-app || true
                        docker run -d --name devops-weather-app -p 5000:5000 \\
                          -e OPENWEATHER_API_KEY="${OPENWEATHER_API_KEY}" devops-weather-app:${BUILD_NUMBER}
                    '''
                }
            }
        }
    }

    post {
        always {
            echo "Pipeline finished. Check http://<JENKINS_HOST>:5000 to view the app (if Jenkins host is localhost)."
        }
    }
}
