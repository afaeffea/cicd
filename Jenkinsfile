pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                git branch: 'main', credentialsId: 'github-jenkins-token', url: 'https://github.com/afaeffea/cicd.git'
            }
        }
        
        stage('Verify Workspace') {
            steps {
                bat 'dir "C:\\ProgramData\\Jenkins\\.jenkins\\workspace\\cicd"'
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
                bat 'echo Current directory: %CD%'
                bat 'dir tests'
                bat '"C:\\Users\\User\\AppData\\Local\\Programs\\Python\\Python310\\python.exe" -m pytest "C:\\ProgramData\\Jenkins\\.jenkins\\workspace\\cicd\\tests\\test_app.py" -v --collect-only'
                bat '"C:\\Users\\User\\AppData\\Local\\Programs\\Python\\Python310\\python.exe" -m pytest "C:\\ProgramData\\Jenkins\\.jenkins\\workspace\\cicd\\tests\\test_app.py" -v'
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