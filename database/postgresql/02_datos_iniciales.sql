-- AuditaGlosas HUEM · Datos iniciales (contratos, catálogo y reglas)
-- Motor: PostgreSQL 14 o superior
-- Generado con: python -m scripts.exportar_sql (desde backend/)
-- Datos 100 % sintéticos: no hay información personal real (Ley 1581 de 2012).

BEGIN;

-- eps (3 filas)
INSERT INTO eps (id, codigo, nombre) VALUES (1, 'EPS-ALFA', 'EPS Alfa');
INSERT INTO eps (id, codigo, nombre) VALUES (2, 'EPS-BETA', 'EPS Beta');
INSERT INTO eps (id, codigo, nombre) VALUES (3, 'EPS-GAMMA', 'EPS Gamma');

-- tarifas (19 filas)
INSERT INTO tarifas (id, eps_id, codigo_servicio, valor) VALUES (1, 1, '871121', 62000);
INSERT INTO tarifas (id, eps_id, codigo_servicio, valor) VALUES (2, 1, '890201', 38000);
INSERT INTO tarifas (id, eps_id, codigo_servicio, valor) VALUES (3, 1, '890301', 32000);
INSERT INTO tarifas (id, eps_id, codigo_servicio, valor) VALUES (4, 1, '902210', 18000);
INSERT INTO tarifas (id, eps_id, codigo_servicio, valor) VALUES (5, 1, '903841', 9500);
INSERT INTO tarifas (id, eps_id, codigo_servicio, valor) VALUES (6, 1, 'MED-0001', 450);
INSERT INTO tarifas (id, eps_id, codigo_servicio, valor) VALUES (7, 1, 'MED-0002', 1200);
INSERT INTO tarifas (id, eps_id, codigo_servicio, valor) VALUES (8, 2, '871121', 65000);
INSERT INTO tarifas (id, eps_id, codigo_servicio, valor) VALUES (9, 2, '890201', 41000);
INSERT INTO tarifas (id, eps_id, codigo_servicio, valor) VALUES (10, 2, '890301', 34000);
INSERT INTO tarifas (id, eps_id, codigo_servicio, valor) VALUES (11, 2, '902210', 19500);
INSERT INTO tarifas (id, eps_id, codigo_servicio, valor) VALUES (12, 2, '903841', 10200);
INSERT INTO tarifas (id, eps_id, codigo_servicio, valor) VALUES (13, 2, 'MED-0001', 480);
INSERT INTO tarifas (id, eps_id, codigo_servicio, valor) VALUES (14, 3, '871121', 60000);
INSERT INTO tarifas (id, eps_id, codigo_servicio, valor) VALUES (15, 3, '890201', 36000);
INSERT INTO tarifas (id, eps_id, codigo_servicio, valor) VALUES (16, 3, '902210', 17000);
INSERT INTO tarifas (id, eps_id, codigo_servicio, valor) VALUES (17, 3, '903841', 9000);
INSERT INTO tarifas (id, eps_id, codigo_servicio, valor) VALUES (18, 3, 'MED-0001', 430);
INSERT INTO tarifas (id, eps_id, codigo_servicio, valor) VALUES (19, 3, 'MED-0002', 1100);

-- autorizaciones_requeridas (3 filas)
INSERT INTO autorizaciones_requeridas (id, eps_id, codigo_servicio) VALUES (1, 1, '871121');
INSERT INTO autorizaciones_requeridas (id, eps_id, codigo_servicio) VALUES (2, 2, '871121');
INSERT INTO autorizaciones_requeridas (id, eps_id, codigo_servicio) VALUES (3, 2, '902210');

-- servicios_catalogo (7 filas)
INSERT INTO servicios_catalogo (codigo, descripcion, tipo) VALUES ('871121', 'Radiografía de tórax', 'imagen');
INSERT INTO servicios_catalogo (codigo, descripcion, tipo) VALUES ('890201', 'Consulta de primera vez por medicina general', 'consulta');
INSERT INTO servicios_catalogo (codigo, descripcion, tipo) VALUES ('890301', 'Consulta de control por medicina general', 'consulta');
INSERT INTO servicios_catalogo (codigo, descripcion, tipo) VALUES ('902210', 'Hemograma', 'laboratorio');
INSERT INTO servicios_catalogo (codigo, descripcion, tipo) VALUES ('903841', 'Glucosa en suero', 'laboratorio');
INSERT INTO servicios_catalogo (codigo, descripcion, tipo) VALUES ('MED-0001', 'Acetaminofén 500 mg tableta', 'medicamento');
INSERT INTO servicios_catalogo (codigo, descripcion, tipo) VALUES ('MED-0002', 'Amoxicilina 500 mg cápsula', 'medicamento');

-- soportes_requeridos (3 filas)
INSERT INTO soportes_requeridos (id, tipo_servicio, nombre_soporte) VALUES (1, 'laboratorio', 'Resultado de laboratorio');
INSERT INTO soportes_requeridos (id, tipo_servicio, nombre_soporte) VALUES (2, 'imagen', 'Lectura o informe del examen');
INSERT INTO soportes_requeridos (id, tipo_servicio, nombre_soporte) VALUES (3, 'medicamento', 'Fórmula médica');

-- reglas (8 filas)
INSERT INTO reglas (codigo, nombre, grupo, descripcion, activa) VALUES ('AU-01', 'Falta número de autorización', 'AU', 'Los servicios que la EPS exige autorizar tienen número de autorización.', TRUE);
INSERT INTO reglas (codigo, nombre, grupo, descripcion, activa) VALUES ('FA-01', 'El RIPS no corresponde a la factura', 'FA', 'El RIPS corresponde a la factura (mismo número de factura).', TRUE);
INSERT INTO reglas (codigo, nombre, grupo, descripcion, activa) VALUES ('FA-02', 'Valor total distinto a la suma del RIPS', 'FA', 'El valor total de la factura coincide con la suma de los servicios del RIPS.', TRUE);
INSERT INTO reglas (codigo, nombre, grupo, descripcion, activa) VALUES ('FA-03', 'Códigos distintos entre factura y RIPS', 'FA', 'Cada código facturado tiene su registro en el RIPS y viceversa.', TRUE);
INSERT INTO reglas (codigo, nombre, grupo, descripcion, activa) VALUES ('FA-04', 'Código con formato inválido', 'FA', 'Los códigos de procedimientos y consultas tienen formato válido (6 caracteres).', TRUE);
INSERT INTO reglas (codigo, nombre, grupo, descripcion, activa) VALUES ('SO-01', 'Soporte obligatorio faltante', 'SO', 'La factura incluye los soportes obligatorios según el tipo de servicio.', TRUE);
INSERT INTO reglas (codigo, nombre, grupo, descripcion, activa) VALUES ('TA-01', 'Tarifa distinta a la pactada', 'TA', 'El valor unitario coincide con la tarifa pactada en el contrato de la EPS.', TRUE);
INSERT INTO reglas (codigo, nombre, grupo, descripcion, activa) VALUES ('TA-02', 'Servicio sin tarifa pactada', 'TA', 'El servicio tiene tarifa pactada en el contrato de la EPS.', TRUE);

-- Ajusta los contadores de id después de insertar con id explícito.
SELECT setval(pg_get_serial_sequence('eps', 'id'), (SELECT MAX(id) FROM eps));
SELECT setval(pg_get_serial_sequence('tarifas', 'id'), (SELECT MAX(id) FROM tarifas));
SELECT setval(pg_get_serial_sequence('autorizaciones_requeridas', 'id'), (SELECT MAX(id) FROM autorizaciones_requeridas));
SELECT setval(pg_get_serial_sequence('soportes_requeridos', 'id'), (SELECT MAX(id) FROM soportes_requeridos));

COMMIT;
