pipeline {
    agent any
    tools {
        python 'Python3' // Имя Python, указанное в Global Tool Configuration
    }
    stages {
        stage('Checkout') {
            steps {
                git branch: 'main', credentialsId: 'github-jenkins-token', url: 'https://github.com/afaeffea/cicd.git'
            }
        }
        stage('Install Dependencies') {
            steps {
                bat 'python -m pip install --upgrade pip' // Обновляем pip
                bat 'python -m pip install -r requirements.txt' // Устанавливаем зависимости
            }
        }
        stage('Run Tests') {
            steps {
                bat 'python -m pytest tests/test_app.py -v --junitxml=results.xml'
            }
        }
        stage('Deploy') {
            when { branch 'dev' }
            steps {
                bat 'python app.py'
            }
        }
    }
    post {
        always {
            echo 'Pipeline completed'
        }
        success {
            echo 'Build succeeded!'
        }
        failure {
            echo 'Build failed!'
        }
    }
}