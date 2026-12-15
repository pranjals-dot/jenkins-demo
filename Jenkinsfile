pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo 'Code pulled from Git'
                sh 'ls -la'
            }
        }
        stage('Build') {
            steps {
                echo 'Building now...'
            }
        }
        stage('Test') {
            steps {
                echo 'Testing...'
            }
        }
    }
}
