# config.py - Configuración del sistema y datos iniciales

import pyodbc
import hashlib
from datetime import datetime, timedelta

# Configuración de la base de datos (CORREGIDA)
DATABASE_CONFIG = {
    'server': 'DRAK3',
    'database': 'OCDP',
    'username': 'prueba',  # CORREGIDO: consistencia con app.py (minúsculas)
    'password': 'j12345m6789d',
    'driver': '{ODBC Driver 17 for SQL Server}'
}

# Configuración de email (para notificaciones)
EMAIL_CONFIG = {
    'smtp_server': 'smtp.gmail.com',  # CORREGIDO: servidor SMTP válido
    'smtp_port': 587,
    'email': 'josemanueldioniciozepeda@gmail.com',
    'password': 'J12345m6789dz',
    'use_tls': True
}

# Configuración de archivos
UPLOAD_CONFIG = {
    'upload_folder': 'uploads',
    'max_file_size': 16 * 1024 * 1024,  # 16MB
    'allowed_extensions': {'txt', 'pdf', 'png', 'jpg', 'jpeg', 'gif', 'doc', 'docx', 'xls', 'xlsx', 'zip', 'rar'},
    'image_extensions': {'png', 'jpg', 'jpeg', 'gif'},
    'document_extensions': {'pdf', 'doc', 'docx', 'txt', 'xls', 'xlsx'}
}

# Función para hashear contraseñas
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# Función para conectar a la base de datos (CORREGIDA)
def get_db_connection():
    try:
        connection_string = (
            f"DRIVER={DATABASE_CONFIG['driver']};"
            f"SERVER={DATABASE_CONFIG['server']};"
            f"DATABASE={DATABASE_CONFIG['database']};"
            f"UID={DATABASE_CONFIG['username']};"
            f"PWD={DATABASE_CONFIG['password']};"
            "TrustServerCertificate=yes;"
        )
        conn = pyodbc.connect(connection_string)
        return conn
    except pyodbc.Error as e:
        print(f"Error de conexión ODBC: {e}")
        return None
    except Exception as e:
        print(f"Error de conexión general: {e}")
        return None

# Función para inicializar datos básicos (CORREGIDA)
def initialize_database():
    """
    Inicializa la base de datos con datos básicos para pruebas
    """
    conn = get_db_connection()
    if not conn:
        print("No se pudo conectar a la base de datos")
        return False
    
    cursor = conn.cursor()
    
    try:
        # Verificar si las tablas existen antes de insertar
        try:
            cursor.execute("SELECT COUNT(*) FROM INFORMATION_SCHEMA.TABLES WHERE TABLE_NAME = 'Empresas'")
            if cursor.fetchone()[0] == 0:
                print("La tabla 'Empresas' no existe. Verifica el esquema de la base de datos.")
                return False
        except Exception as e:
            print(f"Error verificando estructura de BD: {e}")
            return False

        # Insertar empresa principal
        cursor.execute("""
            IF NOT EXISTS (SELECT 1 FROM Empresas WHERE ID_Empresa = 'EMP0001')
            INSERT INTO Empresas (ID_Empresa, Nombre, RFC, Direccion, Telefono, Email)
            VALUES ('EMP0001', 'Mi Empresa S.A. de C.V.', 'MEE123456789', 'Av. Principal #123, Ciudad', '555-0123', 'contacto@miempresa.com')
        """)
        
        # Insertar departamentos principales
        departamentos = [
            ('DEPT001', 'Gerencia', 'Dirección general de la empresa', 'Piso 3, Oficina 301'),
            ('DEPT002', 'Recursos Humanos', 'Gestión del capital humano', 'Piso 2, Oficina 201'),
            ('DEPT003', 'Sistemas', 'Tecnologías de la información', 'Piso 1, Oficina 101'),
            ('DEPT004', 'Contaduría', 'Contabilidad y finanzas', 'Piso 2, Oficina 205'),
            ('DEPT005', 'Marketing', 'Mercadotecnia y publicidad', 'Piso 1, Oficina 105'),
            ('DEPT006', 'Compras', 'Adquisiciones y proveedores', 'Piso 1, Oficina 103'),
            ('DEPT007', 'Tesorería', 'Manejo de recursos financieros', 'Piso 2, Oficina 203'),
            ('DEPT008', 'Seguridad', 'Seguridad y vigilancia', 'Planta Baja, Recepción'),
            ('DEPT009', 'Seguridad e Higiene', 'Seguridad industrial', 'Piso 1, Oficina 107'),
            ('DEPT010', 'Almacén', 'Control de inventarios', 'Planta Baja, Bodega')
        ]
        
        for dept in departamentos:
            cursor.execute("""
                IF NOT EXISTS (SELECT 1 FROM Departamentos WHERE ID_Departamento = ?)
                INSERT INTO Departamentos (ID_Departamento, Nombre, Descripcion, Ubicacion, ID_Empresa, Estatus)
                VALUES (?, ?, ?, ?, 'EMP0001', 1)
            """, (dept[0], dept[0], dept[1], dept[2], dept[3]))
        
        # Insertar empleados básicos
        empleados_base = [
            ('EMP0001', 'Juan Carlos', 'García', 'López', 'juan.garcia@miempresa.com', '555-1001', 'DEPT001', None),
            ('EMP0002', 'María Elena', 'Rodríguez', 'Martínez', 'maria.rodriguez@miempresa.com', '555-1002', 'DEPT002', 'EMP0001'),
            ('EMP0003', 'Carlos Alberto', 'López', 'Hernández', 'carlos.lopez@miempresa.com', '555-1003', 'DEPT003', 'EMP0001'),
            ('EMP0004', 'Ana Sofía', 'Martínez', 'González', 'ana.martinez@miempresa.com', '555-1004', 'DEPT004', 'EMP0001'),
            ('EMP0005', 'Luis Fernando', 'González', 'Pérez', 'luis.gonzalez@miempresa.com', '555-1005', 'DEPT005', 'EMP0001'),
            ('EMP0006', 'Carmen Rosa', 'Pérez', 'Sánchez', 'carmen.perez@miempresa.com', '555-1006', 'DEPT006', 'EMP0002'),
            ('EMP0007', 'Roberto', 'Sánchez', 'Torres', 'roberto.sanchez@miempresa.com', '555-1007', 'DEPT007', 'EMP0004'),
            ('EMP0008', 'Patricia', 'Torres', 'Ramírez', 'patricia.torres@miempresa.com', '555-1008', 'DEPT008', 'EMP0001'),
        ]
        
        for emp in empleados_base:
            cursor.execute("""
                IF NOT EXISTS (SELECT 1 FROM Empleados WHERE ID_Empleado = ?)
                INSERT INTO Empleados (ID_Empleado, Nombre, Apellido_P, Apellido_M, Email, Telefono, 
                                     ID_Departamento, JefeInmediato, Fecha_Ingreso, Activo, EquipoComputo, Red)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, GETDATE(), 1, 'No asignado', 'Red_General')
            """, (emp[0], emp[0], emp[1], emp[2], emp[3], emp[4], emp[5], emp[6], emp[7]))
        
        # Insertar usuarios básicos
        usuarios_base = [
            ('USR0001', 'admin', hash_password('admin123'), 'Administrador del sistema', 'DEPT001', 'EMP0001', None),
            ('USR0002', 'rh.manager', hash_password('rh123'), 'Gerente de Recursos Humanos', 'DEPT002', 'EMP0002', 'EMP0001'),
            ('USR0003', 'sistemas', hash_password('sys123'), 'Administrador de Sistemas', 'DEPT003', 'EMP0003', 'EMP0001'),
            ('USR0004', 'contador', hash_password('cont123'), 'Contador General', 'DEPT004', 'EMP0004', 'EMP0001'),
            ('USR0005', 'marketing', hash_password('mkt123'), 'Gerente de Marketing', 'DEPT005', 'EMP0005', 'EMP0001'),
        ]
        
        for usr in usuarios_base:
            cursor.execute("""
                IF NOT EXISTS (SELECT 1 FROM Usuarios WHERE ID_Usuario = ?)
                INSERT INTO Usuarios (ID_Usuario, Usuario, Contraseña, Descripcion_Accesos, 
                                    ID_Departamento, ID_Empleado, JefeInmediato, Activo)
                VALUES (?, ?, ?, ?, ?, ?, ?, 1)
            """, (usr[0], usr[0], usr[1], usr[2], usr[3], usr[4], usr[5], usr[6]))
        
        # Insertar almacenes básicos
        try:
            cursor.execute("SELECT COUNT(*) FROM INFORMATION_SCHEMA.TABLES WHERE TABLE_NAME = 'Almacenes'")
            if cursor.fetchone()[0] > 0:
                almacenes = [
                    ('ALM001', 'Almacén General', 'Bodega Principal, Planta Baja', 'General', 'EMP0001', 'EMP0006'),
                    ('ALM002', 'Almacén TI', 'Cuarto de Servidores, Piso 1', 'Tecnología', 'EMP0001', 'EMP0003'),
                    ('ALM003', 'Archivo Documentos', 'Archivo General, Piso 2', 'Documentación', 'EMP0001', 'EMP0002'),
                ]
                
                for alm in almacenes:
                    cursor.execute("""
                        IF NOT EXISTS (SELECT 1 FROM Almacenes WHERE ID_Almacen = ?)
                        INSERT INTO Almacenes (ID_Almacen, Nombre, Ubicacion, Tipo, ID_Empresa, JefeDepartamento)
                        VALUES (?, ?, ?, ?, ?, ?)
                    """, (alm[0], alm[0], alm[1], alm[2], alm[3], alm[4], alm[5]))
        except Exception as e:
            print(f"Tabla Almacenes no existe, omitiendo inserción: {e}")
        
        # Insertar algunos eventos de ejemplo
        try:
            cursor.execute("SELECT COUNT(*) FROM INFORMATION_SCHEMA.TABLES WHERE TABLE_NAME = 'Eventos'")
            if cursor.fetchone()[0] > 0:
                eventos_ejemplo = [
                    ('EVT001', 'Junta Mensual Gerencial', 'Revisión de KPIs y objetivos mensuales', 
                     datetime.now() + timedelta(days=7), datetime.now() + timedelta(days=7, hours=2),
                     'Sala de Juntas Principal', 'EMP0001', 5000.00, 'Junta'),
                    ('EVT002', 'Capacitación de Sistemas', 'Actualización en nuevas tecnologías',
                     datetime.now() + timedelta(days=14), datetime.now() + timedelta(days=14, hours=4),
                     'Aula de Capacitación', 'EMP0003', 8000.00, 'Capacitación'),
                    ('EVT003', 'Evaluación de Desempeño', 'Evaluaciones trimestrales de personal',
                     datetime.now() + timedelta(days=21), datetime.now() + timedelta(days=23),
                     'Oficinas RH', 'EMP0002', 3000.00, 'Evaluación'),
                ]
                
                for evt in eventos_ejemplo:
                    cursor.execute("""
                        IF NOT EXISTS (SELECT 1 FROM Eventos WHERE ID_Evento = ?)
                        INSERT INTO Eventos (ID_Evento, Nombre_Evento, Descripcion, Fecha_Inicio, Fecha_Fin, 
                                           Ubicacion, ID_Responsable, Presupuesto, Tipo_Evento, Estado)
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 'Planificado')
                    """, (evt[0], evt[0], evt[1], evt[2], evt[3], evt[4], evt[5], evt[6], evt[7], evt[8]))
        except Exception as e:
            print(f"Tabla Eventos no existe, omitiendo inserción: {e}")
        
        # Insertar inventario TI básico
        try:
            cursor.execute("SELECT COUNT(*) FROM INFORMATION_SCHEMA.TABLES WHERE TABLE_NAME = 'InventarioTI'")
            if cursor.fetchone()[0] > 0:
                inventario_ti = [
                    ('TI001', 'Computadora Desktop', 'Dell', 'OptiPlex 7090', 'DL7090001', 'COMP001', 'Windows 11 Pro',
                     datetime.now() - timedelta(days=365), 'Activo', 'Oficina Gerencia', 'EMP0001', 'ALM002'),
                    ('TI002', 'Laptop', 'HP', 'EliteBook 840', 'HP840002', 'LAP001', 'Windows 11 Pro',
                     datetime.now() - timedelta(days=180), 'Activo', 'Oficina RH', 'EMP0002', 'ALM002'),
                    ('TI003', 'Impresora', 'Canon', 'imageRUNNER 2625i', 'CR2625003', 'IMP001', 'No aplica',
                     datetime.now() - timedelta(days=90), 'Activo', 'Área Común Piso 2', None, 'ALM002'),
                ]
                
                for ti in inventario_ti:
                    cursor.execute("""
                        IF NOT EXISTS (SELECT 1 FROM InventarioTI WHERE ID_Activo = ?)
                        INSERT INTO InventarioTI (ID_Activo, Tipo_Activo, Marca, Modelo, Numero_Serie, Codigo_Interno, 
                                                Sistema_Operativo, Fecha_Adquisicion, Estado, Ubicacion, Usuario_Asignado, ID_Almacen, Observaciones)
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'Sin observaciones')
                    """, (ti[0], ti[0], ti[1], ti[2], ti[3], ti[4], ti[5], ti[6], ti[7], ti[8], ti[9], ti[10], ti[11]))
        except Exception as e:
            print(f"Tabla InventarioTI no existe, omitiendo inserción: {e}")
        
        conn.commit()
        print("Base de datos inicializada correctamente con datos de ejemplo")
        return True
        
    except Exception as e:
        conn.rollback()
        print(f"Error inicializando la base de datos: {e}")
        return False
    finally:
        conn.close()

# Roles y permisos por departamento (ACTUALIZADOS)
DEPARTAMENTO_PERMISOS = {
    'Gerencia': {
        'puede_ver_todo': True,
        'puede_editar_empleados': True,
        'puede_generar_reportes': True,
        'puede_aprobar_compras': True,
        'puede_ver_finanzas': True,
        'modulos_acceso': ['empleados', 'rh', 'eventos', 'sistemas', 'contaduria', 'gerencia', 'marketing', 'compras', 'tesoreria', 'almacen', 'maquinaria']
    },
    'Recursos Humanos': {
        'puede_ver_todo': False,
        'puede_editar_empleados': True,
        'puede_generar_reportes': True,
        'puede_aprobar_compras': False,
        'puede_ver_finanzas': False,
        'modulos_acceso': ['empleados', 'rh', 'eventos', 'almacen']
    },
    'Sistemas': {
        'puede_ver_todo': False,
        'puede_editar_empleados': False,
        'puede_generar_reportes': True,
        'puede_aprobar_compras': False,
        'puede_ver_finanzas': False,
        'modulos_acceso': ['empleados', 'sistemas', 'inventario_ti', 'maquinaria']
    },
    'Contaduría': {
        'puede_ver_todo': False,
        'puede_editar_empleados': False,
        'puede_generar_reportes': True,
        'puede_aprobar_compras': True,
        'puede_ver_finanzas': True,
        'modulos_acceso': ['empleados', 'contaduria', 'tesoreria', 'compras']
    },
    'Marketing': {
        'puede_ver_todo': False,
        'puede_editar_empleados': False,
        'puede_generar_reportes': True,
        'puede_aprobar_compras': False,
        'puede_ver_finanzas': False,
        'modulos_acceso': ['empleados', 'marketing', 'eventos', 'campanas']
    },
    'Compras': {
        'puede_ver_todo': False,
        'puede_editar_empleados': False,
        'puede_generar_reportes': True,
        'puede_aprobar_compras': True,
        'puede_ver_finanzas': False,
        'modulos_acceso': ['empleados', 'compras', 'almacen', 'proveedores']
    },
    'Tesorería': {
        'puede_ver_todo': False,
        'puede_editar_empleados': False,
        'puede_generar_reportes': True,
        'puede_aprobar_compras': False,
        'puede_ver_finanzas': True,
        'modulos_acceso': ['empleados', 'tesoreria', 'contaduria']
    },
    'Seguridad': {
        'puede_ver_todo': False,
        'puede_editar_empleados': False,
        'puede_generar_reportes': False,
        'puede_aprobar_compras': False,
        'puede_ver_finanzas': False,
        'modulos_acceso': ['empleados', 'seguridad', 'llaves', 'eventos']
    },
    'Seguridad e Higiene': {
        'puede_ver_todo': False,
        'puede_editar_empleados': False,
        'puede_generar_reportes': True,
        'puede_aprobar_compras': False,
        'puede_ver_finanzas': False,
        'modulos_acceso': ['empleados', 'seguridad_higiene', 'maquinaria']
    },
    'Almacén': {
        'puede_ver_todo': False,
        'puede_editar_empleados': False,
        'puede_generar_reportes': True,
        'puede_aprobar_compras': False,
        'puede_ver_finanzas': False,
        'modulos_acceso': ['empleados', 'almacen', 'inventario', 'compras']
    }
}

# Función para verificar permisos
def tiene_permiso(departamento, accion):
    """
    Verifica si un departamento tiene permiso para realizar una acción
    """
    if departamento not in DEPARTAMENTO_PERMISOS:
        return False
    
    return DEPARTAMENTO_PERMISOS[departamento].get(accion, False)

def puede_acceder_modulo(departamento, modulo):
    """
    Verifica si un departamento puede acceder a un módulo específico
    """
    if departamento not in DEPARTAMENTO_PERMISOS:
        return False
    
    return modulo in DEPARTAMENTO_PERMISOS[departamento].get('modulos_acceso', [])

# Configuraciones de la aplicación
class Config:
    # Configuraciones básicas
    SECRET_KEY = 'tu_clave_secreta_super_segura_aqui_cambiar_en_produccion'
    
    # Configuraciones de sesión
    PERMANENT_SESSION_LIFETIME = timedelta(hours=8)  # 8 horas de sesión
    SESSION_COOKIE_SECURE = False  # Cambiar a True solo en HTTPS/producción
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = 'Lax'
    
    # Configuraciones de archivos
    MAX_CONTENT_LENGTH = UPLOAD_CONFIG['max_file_size']
    
    # Configuraciones de base de datos
    DATABASE = DATABASE_CONFIG
    
    # Configuraciones de email
    MAIL_SETTINGS = EMAIL_CONFIG
    
    # Configuraciones de logging
    LOG_FILE = 'logs/empresa_system.log'
    LOG_LEVEL = 'INFO'
    LOG_FORMAT = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    
    # Configuraciones de backup
    BACKUP_FOLDER = 'backups'
    AUTO_BACKUP = True
    BACKUP_FREQUENCY_HOURS = 24
    
    # Configuraciones de seguridad
    FAILED_LOGIN_ATTEMPTS_LIMIT = 5
    ACCOUNT_LOCKOUT_DURATION_MINUTES = 30
    PASSWORD_MIN_LENGTH = 6
    REQUIRE_PASSWORD_CHANGE_DAYS = 90

# Función para generar ID siguiente (MEJORADA)
def generar_id_siguiente(tabla, prefijo, cursor):
    """
    Genera el siguiente ID para una tabla específica
    """
    try:
        # Mapeo de tablas a campos ID
        id_field_mapping = {
            'Empleados': 'ID_Empleado',
            'Usuarios': 'ID_Usuario',
            'RecursosHumanos': 'ID_RH',
            'Eventos': 'ID_Evento',
            'InventarioTI': 'ID_Activo',
            'Departamentos': 'ID_Departamento',
            'Empresas': 'ID_Empresa',
            'Almacenes': 'ID_Almacen'
        }
        
        id_field = id_field_mapping.get(tabla)
        if not id_field:
            # Fallback para tablas no mapeadas
            id_field = f"ID_{tabla[:-1] if tabla.endswith('s') else tabla}"
        
        query = f"""
            SELECT MAX(CAST(SUBSTRING({id_field}, {len(prefijo)+1}, 10) AS INT)) 
            FROM {tabla} 
            WHERE {id_field} LIKE '{prefijo}%'
        """
        cursor.execute(query)
        result = cursor.fetchone()
        max_id = result[0] if result and result[0] else 0
        return f"{prefijo}{max_id + 1:04d}"
    except Exception as e:
        print(f"Error generando ID para {tabla}: {e}")
        return f"{prefijo}0001"

# Función para validar conexión de base de datos
def test_database_connection():
    """
    Prueba la conexión a la base de datos y retorna información útil
    """
    conn = get_db_connection()
    if not conn:
        return False, "No se pudo establecer conexión"
    
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT @@VERSION")
        version = cursor.fetchone()[0]
        
        # Verificar tablas principales
        tables_to_check = ['Empleados', 'Usuarios', 'Departamentos', 'Empresas']
        existing_tables = []
        
        for table in tables_to_check:
            cursor.execute(f"SELECT COUNT(*) FROM INFORMATION_SCHEMA.TABLES WHERE TABLE_NAME = '{table}'")
            if cursor.fetchone()[0] > 0:
                existing_tables.append(table)
        
        conn.close()
        return True, {
            'version': version,
            'existing_tables': existing_tables,
            'missing_tables': list(set(tables_to_check) - set(existing_tables))
        }
    except Exception as e:
        conn.close()
        return False, f"Error ejecutando consultas de prueba: {e}"

# Si se ejecuta directamente, inicializar la base de datos
if __name__ == "__main__":
    print("=== SISTEMA DE ADMINISTRACIÓN EMPRESARIAL ===")
    print("Probando conexión a la base de datos...")
    
    success, info = test_database_connection()
    if success:
        print("✅ Conexión exitosa")
        print(f"Versión SQL Server: {info['version'][:50]}...")
        print(f"Tablas existentes: {', '.join(info['existing_tables'])}")
        if info['missing_tables']:
            print(f"⚠️  Tablas faltantes: {', '.join(info['missing_tables'])}")
        
        print("\nInicializando base de datos con datos de ejemplo...")
        if initialize_database():
            print("✅ Base de datos inicializada correctamente")
            print("\n=== USUARIOS CREADOS ===")
            print("Usuario: admin | Contraseña: admin123 | Departamento: Gerencia")
            print("Usuario: rh.manager | Contraseña: rh123 | Departamento: Recursos Humanos")
            print("Usuario: sistemas | Contraseña: sys123 | Departamento: Sistemas")
            print("Usuario: contador | Contraseña: cont123 | Departamento: Contaduría")
            print("Usuario: marketing | Contraseña: mkt123 | Departamento: Marketing")
            print("\n¡Listo para usar el sistema!")
        else:
            print("❌ Error inicializando la base de datos")
    else:
        print(f"❌ Error de conexión: {info}")
        print("\nVerifica:")
        print("1. Que SQL Server esté ejecutándose")
        print("2. Que la base de datos 'OCDP' exista")
        print("3. Que el usuario 'prueba' tenga permisos")
        print("4. Que el ODBC Driver 17 for SQL Server esté instalado")