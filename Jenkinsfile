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
                bat '"C:\\Users\\User\\AppData\\Local\\Programs\\Python\\Python310\\python.exe" -m ensurepip --upgrade'
                bat '"C:\\Users\\User\\AppData\\Local\\Programs\\Python\\Python310\\python.exe" -m pip install --upgrade pip'
                bat '"C:\\Users\\User\\AppData\\Local\\Programs\\Python\\Python310\\python.exe" -m pip install -r requirements.txt'
                bat '"C:\\Users\\User\\AppData\\Local\\Programs\\Python\\Python310\\python.exe" -m pip install pytest'
            }
        }
        
        stage('Run Tests') {
            steps {
                bat '"C:\\Users\\User\\AppData\\Local\\Programs\\Python\\Python310\\python.exe" -m pytest test_app.py -v'
            }
        }
        
        stage('Deploy') {
            when { 
                branch 'dev' 
            }
            steps {
                bat 'start /B "C:\\Users\\User\\AppData\\Local\\Programs\\Python\\Python310\\python.exe" app.py'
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