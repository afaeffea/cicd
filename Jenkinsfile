pipeline {
    agent any
    tools {
        python 'Python3'  // Имя из Global Tool Configuration
    }
    stages {
        stage('Checkout') {
            steps {
                git branch: 'main', credentialsId: 'github-jenkins-token', url: 'https://github.com/afaeffea/cicd.git'            }
        }
        stage('Install Dependencies') {
            steps {
                sh 'pip install -r requirements.txt'
            }
        }
        stage('Run Tests') {  // CI: Автотесты
            steps {
                sh 'pytest tests/test_app.py -v'
            }
            post {
                always {
                    junit 'tests/*.xml'  // Для отчета (если pytest генерирует JUnit XML: добавьте --junitxml=results.xml в pytest)
                }
            }
        }
        stage('Deploy') {  // CD: Простой деплой (запустить app)
            when { branch 'dev' }  // Только для dev ветки, для демонстрации CD
            steps {
                sh 'python app.py'  // Или более сложный деплой, напр. docker build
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