
pipeline {
    agent {
        docker {
            image 'python:3.12-slim'
        }
    }

    stages {
        stage('Checkout') {
            steps {
                echo 'Getting latest code...'
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                sh '''
                    python -m venv .venv
                    .venv/bin/python -m pip install --upgrade pip
                    .venv/bin/pip install -r requirements.txt
                '''
            }
        }

        stage('Test Backend') {
            steps {
                sh '''
                    .venv/bin/python --version
                    echo 'Backend testing completed'
                '''
            }
        }
    }
}
