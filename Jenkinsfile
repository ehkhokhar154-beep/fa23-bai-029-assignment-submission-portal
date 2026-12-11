pipeline {
    agent {
        label 'fa23-bai-029-linux'
    }

    environment {
        RECEIVER_URL = 'http://host.docker.internal:5001/report'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Environment Check') {
            steps {
                echo "Job Name: ${env.JOB_NAME}"
                echo "Build Number: ${env.BUILD_NUMBER}"
                echo "Agent Name: ${env.NODE_NAME}"
                sh 'python3 --version && pwd'
            }
        }

        stage('Install Dependencies') {
            steps {
                sh '''
                    python3 -m venv .venv
                    . .venv/bin/activate
                    pip install --upgrade pip
                    pip install -r requirements.txt
                '''
            }
        }

        stage('Test') {
            steps {
                sh '''
                    . .venv/bin/activate
                    PYTHONPATH=. pytest tests/test_portal.py --json-report --json-report-file=raw_pytest.json -v
                '''
            }
        }

        stage('Generate Report') {
            steps {
                echo "Generating JSON report from test results..."
            }
        }

        stage('Archive Artifacts') {
            steps {
                echo "Archiving build artifacts..."
            }
        }

        stage('Send Report') {
            steps {
                echo "Sending report to local receiver..."
            }
        }
    }

    post {
        always {
            sh '''
                if [ -d .venv ]; then
                    . .venv/bin/activate
                    python3 -c "
import json, os
from datetime import datetime, timezone

raw = {}
if os.path.exists('raw_pytest.json'):
    with open('raw_pytest.json', encoding='utf-8') as f:
        raw = json.load(f)

summary = raw.get('summary', {})
total = int(summary.get('total', 0))
passed = int(summary.get('passed', 0))
failed = int(summary.get('failed', 0))

report = {
    'student_reg_no': 'FA23-BAI-029',
    'job_name': os.environ.get('JOB_NAME', ''),
    'build_number': os.environ.get('BUILD_NUMBER', ''),
    'agent_name': os.environ.get('NODE_NAME', ''),
    'timestamp': datetime.now(timezone.utc).isoformat(),
    'total_tests': total,
    'passed': passed,
    'failed': failed,
    'build_status': 'PASSED' if failed == 0 and total > 0 else 'FAILED',
    'tests': [
        {
            'name': item.get('nodeid'),
            'outcome': item.get('outcome')
        }
        for item in raw.get('tests', [])
    ]
}

with open('test_report.json', 'w', encoding='utf-8') as out:
    json.dump(report, out, indent=2)
"
                fi
            '''
            archiveArtifacts artifacts: 'test_report.json, raw_pytest.json', allowEmptyArchive: true
            sh '''
                if [ -f test_report.json ]; then
                    curl -f -s -X POST "${RECEIVER_URL}" \
                         -H "Content-Type: application/json" \
                         -d @test_report.json || true
                fi
            '''
        }
    }
}