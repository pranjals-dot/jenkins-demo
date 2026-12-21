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
                        sh "${scannerHome}/bin/sonar-scanner -Dsonar.projectKey=demo-app -Dsonar.sources=. -Dsonar.exclusions=venv/**,.scannerwork/**,sonar-*.json,sonar-report.html,coverage.xml,test-results.xml -Dsonar.coverage.exclusions=sonar_report.py,test_app.py -Dsonar.python.version=3 -Dsonar.python.coverage.reportPaths=coverage.xml -Dsonar.qualitygate.wait=true"
                    }
                }
            }
        }
        stage('Build Docker Image') {
            steps {
                sh '''
                    docker build -t demo-app:${BUILD_NUMBER} -t demo-app:latest .
                    docker run --rm demo-app:latest
                '''
            }
        }
    }

    post {
        always {
            withCredentials([string(credentialsId: 'sonar-token', variable: 'SONAR_TOKEN')]) {
                sh '''
                    curl -s -u "$SONAR_TOKEN:" "http://172.16.2.202:9000/api/measures/component?component=demo-app&metricKeys=ncloc,coverage,bugs,vulnerabilities,code_smells,duplicated_lines_density,alert_status" -o sonar-measures.json
                    curl -s -u "$SONAR_TOKEN:" "http://172.16.2.202:9000/api/issues/search?projects=demo-app&ps=500" -o sonar-issues.json
                '''
            }
            sh 'python3 sonar_report.py'
            archiveArtifacts artifacts: 'sonar-*.json,sonar-report.html', fingerprint: true
        }
        failure {
            emailext to: 'pranjal.s@lirisoft.com',
                     subject: "FAILED: ${env.JOB_NAME} #${env.BUILD_NUMBER}",
                     mimeType: 'text/html',
                     attachmentsPattern: 'sonar-report.html,sonar-*.json',
                     body: '<p>The build failed.</p><p>Details: ${BUILD_URL}console</p>${FILE,path="sonar-report.html"}'
        }
        success {
            emailext to: 'raghav.g@lirisoft.com',
                     subject: "PASSED: ${env.JOB_NAME} #${env.BUILD_NUMBER}",
                     mimeType: 'text/html',
                     attachmentsPattern: 'sonar-report.html,sonar-*.json',
                     body: '<p>The build passed.</p><p>Details: ${BUILD_URL}</p>${FILE,path="sonar-report.html"}'
        }
    }
}
