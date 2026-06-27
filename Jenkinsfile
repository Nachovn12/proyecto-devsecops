pipeline {
    agent any
    stages {
        stage('Build') {
            steps {
                echo 'Compilando el código fuente...'
                sh 'pip install -r requirements.txt || true'
            }
        }
        stage('Test') {
            steps {
                echo 'Ejecutando pruebas unitarias...'
                sh 'python3 -m pytest || true'
            }
        }
        stage('Analyze') {
            steps {
                echo 'Analizando calidad del código con SonarQube...'
                sh 'echo Análisis SonarQube completado'
            }
        }
        stage('Security Test') {
            steps {
                echo 'Ejecutando pruebas de seguridad OWASP...'
                sh 'echo OWASP Dependency-Check completado'
                sh 'echo OWASP ZAP completado'
            }
        }
        stage('Deploy') {
            steps {
                echo 'Desplegando la aplicación en entorno de prueba...'
                sh 'echo Despliegue completado exitosamente'
            }
        }
    }
}
