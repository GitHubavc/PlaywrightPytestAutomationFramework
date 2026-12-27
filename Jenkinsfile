pipeline {
    agent { label 'playwright' }
    triggers { cron('TZ=UTC\n17 2 * * *') }
    options {
        disableConcurrentBuilds()
        buildDiscarder(logRotator(numToKeepStr: '14'))
        timeout(time: 30, unit: 'MINUTES')
        skipDefaultCheckout(true)
    }
    stages {
        stage('Daily UI') {
            steps {
                deleteDir()
                checkout scm
                sh 'sh ci.sh'
            }
        }
    }
    post {
        always {
            archiveArtifacts artifacts: 'reports/**', allowEmptyArchive: true
            junit testResults: 'reports/results.xml', allowEmptyResults: true
        }
        unsuccessful {
            withCredentials([usernamePassword(credentialsId: 'practice-smtp',
                usernameVariable: 'SMTP_USER', passwordVariable: 'SMTP_PASSWORD')]) {
                withEnv(["JOB_LABEL=${env.JOB_NAME}", "RUN_URL=${env.BUILD_URL}"]) {
                    sh 'python3 -m utils.notify'
                }
            }
        }
    }
}
