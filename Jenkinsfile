pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo 'Code pulled from Git'
                sh 'ls -la'
            }
        }
        stage('Test') {
            steps {
                sh '''
                    python3 -m venv venv
                    . venv/bin/activate
                    pip install pytest pytest-cov
                    pytest --cov=app --cov-report=xml:coverage.xml --junitxml=test-results.xml
                '''
            }
            post {
                always {
                    junit 'test-results.xml'
                }
            }
        }
        stage('SonarQube Analysis') {
            steps {
                script {
                    def scannerHome = tool 'sonar-scanner'
                    withSonarQubeEnv('sonarqube') {
                        sh "${scannerHome}/bin/sonar-scanner -Dsonar.projectKey=demo-app -Dsonar.sources=. -Dsonar.exclusions=venv/**,.scannerwork/** -Dsonar.python.version=3 -Dsonar.python.coverage.reportPaths=coverage.xml -Dsonar.qualitygate.wait=true"
                    }
                }
            }
        }
    }

    post {
        failure {
            emailext to: 'YOUR-REAL-ADDRESS@gmail.com',
                     subject: "FAILED: ${env.JOB_NAME} #${env.BUILD_NUMBER}",
                     body: "The build failed.\nDetails: ${env.BUILD_URL}console"
        }
        success {
            emailext to: 'YOUR-REAL-ADDRESS@gmail.com',
                     subject: "PASSED: ${env.JOB_NAME} #${env.BUILD_NUMBER}",
                     body: "The build passed.\nDetails: ${env.BUILD_URL}"
        }
    }
}
