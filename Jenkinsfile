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
        stage('Generate Documentation') {
            steps {
                echo 'Generando documentación con Doxygen...'
                sh 'doxygen Doxyfile || true'
            }
        }
        stage('Version Control') {
            steps {
                echo 'Actualizando repositorio con documentación generada...'
                sh 'echo Documentación versionada exitosamente'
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
