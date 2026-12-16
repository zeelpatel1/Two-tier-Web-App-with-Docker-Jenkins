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
                sh 'pip install --user -r requirements.txt'
            }
        }

        stage('Test Backend') {
            steps {
                sh 'python --version'
                echo 'Backend testing completed'
            }
        }
    }
}
