
pipeline {
    agent {
        docker {
            image 'python:3.12-slim'
        }
    }

    stages {

        stage('Checkout Code') {
            steps {
                checkout scm
            }
        }

        stage('Build and Start Containers') {
            steps {
                sh 'docker compose up -d --build'
            }
        }

        stage('Check Containers') {
            steps {
                sh 'docker compose ps'
            }
        }
    }

    post {
        always {
            echo 'Pipeline execution completed!'
        }
    }
}
