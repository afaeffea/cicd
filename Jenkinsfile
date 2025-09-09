pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                git branch: 'main', credentialsId: 'github-jenkins-token', url: 'https://github.com/afaeffea/cicd.git'
            }
        }
        
        stage('Install Dependencies') {
            steps {
                bat 'pip install -r requirements.txt'
            }
        }
        
        stage('Run Tests') {
            steps {
                bat 'python -m pytest test_app.py -v'
            }
            post {
                always {
                    // Для генерации JUnit отчета сначала нужно настроить pytest
                    // bat 'python -m pytest test_app.py -v --junitxml=test-results.xml'
                    // junit 'test-results.xml'
                }
            }
        }
        
        stage('Deploy') {
            when { 
                branch 'dev' 
            }
            steps {
                // Для Windows лучше использовать запуск в фоне
                bat 'start /B python app.py'
                // Или просто сообщение о деплое
                echo 'Application deployed (simulated for Windows)'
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