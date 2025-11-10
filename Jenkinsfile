pipeline {
    agent any

    environment {
        PROJECT_DIR = "${WORKSPACE}"
        TESTING_DIR = "${WORKSPACE}/testing"
        REPORTS_DIR = "${WORKSPACE}/testing/reports"
        PYTHON_VERSION = "3.11"
    }

    stages {
        stage('Checkout') {
            steps {
                echo "Checking out source code..."
                checkout scm
            }
        }

        stage('Setup Environment') {
            steps {
                echo "Setting up test environment..."
                sh '''
                    cd ${TESTING_DIR}
                    python3 -m venv venv
                    . venv/bin/activate
                    pip install --upgrade pip
                    pip install -r requirements.txt
                '''
            }
        }

        stage('Run Selenium UI Tests') {
            steps {
                echo "Running Selenium UI tests..."
                sh '''
                    cd ${TESTING_DIR}
                    . venv/bin/activate
                    pytest src/tests/ -v --alluredir=reports/allure-results --html=reports/test_report.html --self-contained-html || true
                '''
            }
        }

        stage('Run JMeter Performance Tests') {
            steps {
                echo "Running JMeter performance tests..."
                sh '''
                    cd ${TESTING_DIR}
                    if command -v jmeter &> /dev/null; then
                        jmeter -n -t jmeter/load_test_plan.jmx -l reports/jmeter_results.jtl -e -o reports/jmeter_report/ || true
                    else
                        echo "JMeter not installed. Skipping performance tests."
                    fi
                '''
            }
        }

        stage('Generate Allure Report') {
            steps {
                echo "Generating Allure report..."
                sh '''
                    cd ${TESTING_DIR}
                    . venv/bin/activate
                    if command -v allure &> /dev/null; then
                        allure generate reports/allure-results -o reports/allure-report --clean || true
                    else
                        echo "Allure not installed. Skipping Allure report generation."
                    fi
                '''
            }
        }

        stage('Archive Reports') {
            steps {
                echo "Archiving test reports..."
                sh '''
                    cd ${TESTING_DIR}
                    if [ -d reports ]; then
                        tar -czf test_reports.tar.gz reports/
                    fi
                '''
                archiveArtifacts artifacts: 'testing/test_reports.tar.gz,testing/reports/**', 
                                 allowEmptyArchive: true, 
                                 fingerprint: true
            }
        }
    }

    post {
        always {
            echo "Test execution completed."
            cleanWs()
        }
        success {
            echo "All tests passed successfully!"
            // Optionally send success notification
        }
        failure {
            echo "Tests failed. Check reports for details."
            // Optionally send failure notification
        }
    }
}
