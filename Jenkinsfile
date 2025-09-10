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
                bat '"C:\\Program Files\\Python39\\python.exe" -m pip install -r requirements.txt'
                bat '"C:\\Program Files\\Python39\\python.exe" -m pip install pytest'
            }
        }
        
        stage('Run Tests') {
            steps {
                bat 'set PYTHONUTF8=1 && python -m pytest test_app.py -v'            
                }
        }
        
        stage('Deploy') {
            when { 
                branch 'dev' 
            }
            steps {
                bat 'start /B python app.py'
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