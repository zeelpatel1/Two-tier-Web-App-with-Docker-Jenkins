
pipeline {
    agent {
        docker {
            image 'python:3.12-slim'
            args '-u root:root'
        }
    }

    stages {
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
                    .venv/bin/python -c "import flask, mysql.connector; print('Backend dependencies working!')"
                '''
            }
        }
    }
}
