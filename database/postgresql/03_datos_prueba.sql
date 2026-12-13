-- AuditaGlosas HUEM · Datos de prueba (lote de demostración validado)
-- Motor: PostgreSQL 14 o superior
-- Generado con: python -m scripts.exportar_sql (desde backend/)
-- Datos 100 % sintéticos: no hay información personal real (Ley 1581 de 2012).

BEGIN;

-- lotes (1 filas)
INSERT INTO lotes (id, nombre, tipo, periodo, estado, fecha_carga, fecha_validacion) VALUES (1, 'Lote de demostración (Sprint 0)', 'general', '2026-06', 'validado', '2026-12-11 22:47:37', '2026-12-11 22:47:37');

-- facturas (12 filas)
INSERT INTO facturas (id, lote_id, eps_id, num_factura, fecha_expedicion, valor_total, rips_num_factura, estado, valor_en_riesgo) VALUES (1, 1, 1, 'FV-1001', '2026-06-11', 38000, 'FV-1001', 'apta', 0);
INSERT INTO facturas (id, lote_id, eps_id, num_factura, fecha_expedicion, valor_total, rips_num_factura, estado, valor_en_riesgo) VALUES (2, 1, 1, 'FV-1002', '2026-06-12', 47500, 'FV-1002', 'apta', 0);
INSERT INTO facturas (id, lote_id, eps_id, num_factura, fecha_expedicion, valor_total, rips_num_factura, estado, valor_en_riesgo) VALUES (3, 1, 2, 'FV-1003', '2026-06-13', 106000, 'FV-1003', 'con_inconsistencias', 106000);
INSERT INTO facturas (id, lote_id, eps_id, num_factura, fecha_expedicion, valor_total, rips_num_factura, estado, valor_en_riesgo) VALUES (4, 1, 2, 'FV-1004', '2026-06-14', 43600, 'FV-1004', 'apta', 0);
INSERT INTO facturas (id, lote_id, eps_id, num_factura, fecha_expedicion, valor_total, rips_num_factura, estado, valor_en_riesgo) VALUES (5, 1, 3, 'FV-1005', '2026-06-15', 41000, 'FV-1005', 'con_inconsistencias', 5000);
INSERT INTO facturas (id, lote_id, eps_id, num_factura, fecha_expedicion, valor_total, rips_num_factura, estado, valor_en_riesgo) VALUES (6, 1, 3, 'FV-1006', '2026-06-16', 32000, 'FV-1006', 'con_inconsistencias', 32000);
INSERT INTO facturas (id, lote_id, eps_id, num_factura, fecha_expedicion, valor_total, rips_num_factura, estado, valor_en_riesgo) VALUES (7, 1, 1, 'FV-1007', '2026-06-17', 56000, 'FV-1007', 'con_inconsistencias', 36000);
INSERT INTO facturas (id, lote_id, eps_id, num_factura, fecha_expedicion, valor_total, rips_num_factura, estado, valor_en_riesgo) VALUES (8, 1, 2, 'FV-1008', '2026-06-18', 60500, 'FV-1008', 'apta', 0);
INSERT INTO facturas (id, lote_id, eps_id, num_factura, fecha_expedicion, valor_total, rips_num_factura, estado, valor_en_riesgo) VALUES (9, 1, 1, 'FV-1009', '2026-06-10', 65200, 'FV-1009', 'con_inconsistencias', 2000);
INSERT INTO facturas (id, lote_id, eps_id, num_factura, fecha_expedicion, valor_total, rips_num_factura, estado, valor_en_riesgo) VALUES (10, 1, 3, 'FV-1010', '2026-06-10', 96000, 'FV-1010', 'apta', 0);
INSERT INTO facturas (id, lote_id, eps_id, num_factura, fecha_expedicion, valor_total, rips_num_factura, estado, valor_en_riesgo) VALUES (11, 1, 2, 'FV-1011', '2026-06-11', 41000, 'FV-1011', 'con_inconsistencias', 41000);
INSERT INTO facturas (id, lote_id, eps_id, num_factura, fecha_expedicion, valor_total, rips_num_factura, estado, valor_en_riesgo) VALUES (12, 1, 1, 'FV-1012', '2026-06-12', 38000, 'FV-1021', 'con_inconsistencias', 38000);

-- items_factura (19 filas)
INSERT INTO items_factura (id, factura_id, codigo, cantidad, valor_unitario) VALUES (1, 1, '890201', 1, 38000);
INSERT INTO items_factura (id, factura_id, codigo, cantidad, valor_unitario) VALUES (2, 2, '890201', 1, 38000);
INSERT INTO items_factura (id, factura_id, codigo, cantidad, valor_unitario) VALUES (3, 2, '903841', 1, 9500);
INSERT INTO items_factura (id, factura_id, codigo, cantidad, valor_unitario) VALUES (4, 3, '890201', 1, 41000);
INSERT INTO items_factura (id, factura_id, codigo, cantidad, valor_unitario) VALUES (5, 3, '871121', 1, 65000);
INSERT INTO items_factura (id, factura_id, codigo, cantidad, valor_unitario) VALUES (6, 4, '890301', 1, 34000);
INSERT INTO items_factura (id, factura_id, codigo, cantidad, valor_unitario) VALUES (7, 4, 'MED-0001', 20, 480);
INSERT INTO items_factura (id, factura_id, codigo, cantidad, valor_unitario) VALUES (8, 5, '890201', 1, 41000);
INSERT INTO items_factura (id, factura_id, codigo, cantidad, valor_unitario) VALUES (9, 6, '890301', 1, 32000);
INSERT INTO items_factura (id, factura_id, codigo, cantidad, valor_unitario) VALUES (10, 7, '890201', 1, 38000);
INSERT INTO items_factura (id, factura_id, codigo, cantidad, valor_unitario) VALUES (11, 7, '902212', 1, 18000);
INSERT INTO items_factura (id, factura_id, codigo, cantidad, valor_unitario) VALUES (12, 8, '890201', 1, 41000);
INSERT INTO items_factura (id, factura_id, codigo, cantidad, valor_unitario) VALUES (13, 8, '902210', 1, 19500);
INSERT INTO items_factura (id, factura_id, codigo, cantidad, valor_unitario) VALUES (14, 9, '890201', 1, 38000);
INSERT INTO items_factura (id, factura_id, codigo, cantidad, valor_unitario) VALUES (15, 9, 'MED-0002', 21, 1200);
INSERT INTO items_factura (id, factura_id, codigo, cantidad, valor_unitario) VALUES (16, 10, '890201', 1, 36000);
INSERT INTO items_factura (id, factura_id, codigo, cantidad, valor_unitario) VALUES (17, 10, '871121', 1, 60000);
INSERT INTO items_factura (id, factura_id, codigo, cantidad, valor_unitario) VALUES (18, 11, '89020', 1, 41000);
INSERT INTO items_factura (id, factura_id, codigo, cantidad, valor_unitario) VALUES (19, 12, '890201', 1, 38000);

-- servicios_rips (19 filas)
INSERT INTO servicios_rips (id, factura_id, clase, codigo, nombre, cantidad, valor_unitario, valor_servicio, num_autorizacion, indice_usuario) VALUES (1, 1, 'consulta', '890201', NULL, 1, 38000, 38000, NULL, 1);
INSERT INTO servicios_rips (id, factura_id, clase, codigo, nombre, cantidad, valor_unitario, valor_servicio, num_autorizacion, indice_usuario) VALUES (2, 2, 'consulta', '890201', NULL, 1, 38000, 38000, NULL, 1);
INSERT INTO servicios_rips (id, factura_id, clase, codigo, nombre, cantidad, valor_unitario, valor_servicio, num_autorizacion, indice_usuario) VALUES (3, 2, 'procedimiento', '903841', NULL, 1, 9500, 9500, NULL, 1);
INSERT INTO servicios_rips (id, factura_id, clase, codigo, nombre, cantidad, valor_unitario, valor_servicio, num_autorizacion, indice_usuario) VALUES (4, 3, 'consulta', '890201', NULL, 1, 41000, 41000, NULL, 1);
INSERT INTO servicios_rips (id, factura_id, clase, codigo, nombre, cantidad, valor_unitario, valor_servicio, num_autorizacion, indice_usuario) VALUES (5, 3, 'procedimiento', '871121', NULL, 1, 65000, 65000, NULL, 1);
INSERT INTO servicios_rips (id, factura_id, clase, codigo, nombre, cantidad, valor_unitario, valor_servicio, num_autorizacion, indice_usuario) VALUES (6, 4, 'consulta', '890301', NULL, 1, 34000, 34000, NULL, 1);
INSERT INTO servicios_rips (id, factura_id, clase, codigo, nombre, cantidad, valor_unitario, valor_servicio, num_autorizacion, indice_usuario) VALUES (7, 4, 'medicamento', 'MED-0001', 'Acetaminofén 500 mg tableta', 20, 480, 9600, NULL, 1);
INSERT INTO servicios_rips (id, factura_id, clase, codigo, nombre, cantidad, valor_unitario, valor_servicio, num_autorizacion, indice_usuario) VALUES (8, 5, 'consulta', '890201', NULL, 1, 41000, 41000, NULL, 1);
INSERT INTO servicios_rips (id, factura_id, clase, codigo, nombre, cantidad, valor_unitario, valor_servicio, num_autorizacion, indice_usuario) VALUES (9, 6, 'consulta', '890301', NULL, 1, 32000, 32000, NULL, 1);
INSERT INTO servicios_rips (id, factura_id, clase, codigo, nombre, cantidad, valor_unitario, valor_servicio, num_autorizacion, indice_usuario) VALUES (10, 7, 'consulta', '890201', NULL, 1, 38000, 38000, NULL, 1);
INSERT INTO servicios_rips (id, factura_id, clase, codigo, nombre, cantidad, valor_unitario, valor_servicio, num_autorizacion, indice_usuario) VALUES (11, 7, 'procedimiento', '902210', NULL, 1, 18000, 18000, NULL, 1);
INSERT INTO servicios_rips (id, factura_id, clase, codigo, nombre, cantidad, valor_unitario, valor_servicio, num_autorizacion, indice_usuario) VALUES (12, 8, 'consulta', '890201', NULL, 1, 41000, 41000, NULL, 1);
INSERT INTO servicios_rips (id, factura_id, clase, codigo, nombre, cantidad, valor_unitario, valor_servicio, num_autorizacion, indice_usuario) VALUES (13, 8, 'procedimiento', '902210', NULL, 1, 19500, 19500, 'AUT-55821', 1);
INSERT INTO servicios_rips (id, factura_id, clase, codigo, nombre, cantidad, valor_unitario, valor_servicio, num_autorizacion, indice_usuario) VALUES (14, 9, 'consulta', '890201', NULL, 1, 38000, 38000, NULL, 1);
INSERT INTO servicios_rips (id, factura_id, clase, codigo, nombre, cantidad, valor_unitario, valor_servicio, num_autorizacion, indice_usuario) VALUES (15, 9, 'medicamento', 'MED-0002', 'Amoxicilina 500 mg cápsula', 21, 1200, 25200, NULL, 1);
INSERT INTO servicios_rips (id, factura_id, clase, codigo, nombre, cantidad, valor_unitario, valor_servicio, num_autorizacion, indice_usuario) VALUES (16, 10, 'consulta', '890201', NULL, 1, 36000, 36000, NULL, 1);
INSERT INTO servicios_rips (id, factura_id, clase, codigo, nombre, cantidad, valor_unitario, valor_servicio, num_autorizacion, indice_usuario) VALUES (17, 10, 'procedimiento', '871121', NULL, 1, 60000, 60000, NULL, 1);
INSERT INTO servicios_rips (id, factura_id, clase, codigo, nombre, cantidad, valor_unitario, valor_servicio, num_autorizacion, indice_usuario) VALUES (18, 11, 'consulta', '89020', NULL, 1, 41000, 41000, NULL, 1);
INSERT INTO servicios_rips (id, factura_id, clase, codigo, nombre, cantidad, valor_unitario, valor_servicio, num_autorizacion, indice_usuario) VALUES (19, 12, 'consulta', '890201', NULL, 1, 38000, 38000, NULL, 1);

-- soportes_factura (6 filas)
INSERT INTO soportes_factura (id, factura_id, nombre) VALUES (1, 2, 'Resultado de laboratorio');
INSERT INTO soportes_factura (id, factura_id, nombre) VALUES (2, 4, 'Fórmula médica');
INSERT INTO soportes_factura (id, factura_id, nombre) VALUES (3, 7, 'Resultado de laboratorio');
INSERT INTO soportes_factura (id, factura_id, nombre) VALUES (4, 8, 'Resultado de laboratorio');
INSERT INTO soportes_factura (id, factura_id, nombre) VALUES (5, 9, 'Fórmula médica');
INSERT INTO soportes_factura (id, factura_id, nombre) VALUES (6, 10, 'Lectura o informe del examen');

-- hallazgos (9 filas)
INSERT INTO hallazgos (id, factura_id, regla_codigo, grupo, titulo, detalle, valor_en_riesgo) VALUES (1, 3, 'SO-01', 'SO', 'Soporte obligatorio faltante', '871121 (Radiografía de tórax) requiere «Lectura o informe del examen».', 65000);
INSERT INTO hallazgos (id, factura_id, regla_codigo, grupo, titulo, detalle, valor_en_riesgo) VALUES (2, 3, 'AU-01', 'AU', 'Falta número de autorización', 'EPS Beta exige autorización para 871121 (Radiografía de tórax).', 65000);
INSERT INTO hallazgos (id, factura_id, regla_codigo, grupo, titulo, detalle, valor_en_riesgo) VALUES (3, 5, 'TA-01', 'TA', 'Tarifa distinta a la pactada', '890201 (Consulta de primera vez por medicina general): facturado $41.000, pactado con EPS Gamma $36.000.', 5000);
INSERT INTO hallazgos (id, factura_id, regla_codigo, grupo, titulo, detalle, valor_en_riesgo) VALUES (4, 6, 'TA-02', 'TA', 'Servicio sin tarifa pactada', '890301 (Consulta de control por medicina general) no tiene tarifa en el contrato con EPS Gamma.', 32000);
INSERT INTO hallazgos (id, factura_id, regla_codigo, grupo, titulo, detalle, valor_en_riesgo) VALUES (5, 7, 'FA-03', 'FA', 'Código facturado sin registro en el RIPS', 'El código 902212 aparece en la factura pero no en el RIPS.', 18000);
INSERT INTO hallazgos (id, factura_id, regla_codigo, grupo, titulo, detalle, valor_en_riesgo) VALUES (6, 7, 'FA-03', 'FA', 'Servicio del RIPS no facturado', 'El código 902210 está en el RIPS pero no en la factura.', 18000);
INSERT INTO hallazgos (id, factura_id, regla_codigo, grupo, titulo, detalle, valor_en_riesgo) VALUES (7, 9, 'FA-02', 'FA', 'Valor total distinto a la suma del RIPS', 'Factura: $65.200 · RIPS: $63.200 · diferencia $2.000.', 2000);
INSERT INTO hallazgos (id, factura_id, regla_codigo, grupo, titulo, detalle, valor_en_riesgo) VALUES (8, 11, 'FA-04', 'FA', 'Código con formato inválido', '«89020» no tiene 6 caracteres válidos (dígitos o letras mayúsculas).', 41000);
INSERT INTO hallazgos (id, factura_id, regla_codigo, grupo, titulo, detalle, valor_en_riesgo) VALUES (9, 12, 'FA-01', 'FA', 'El RIPS no corresponde a la factura', 'La factura es FV-1012 y el RIPS reporta FV-1021. Causaría la devolución de la cuenta.', 38000);

-- Ajusta los contadores de id después de insertar con id explícito.
SELECT setval(pg_get_serial_sequence('lotes', 'id'), (SELECT MAX(id) FROM lotes));
SELECT setval(pg_get_serial_sequence('facturas', 'id'), (SELECT MAX(id) FROM facturas));
SELECT setval(pg_get_serial_sequence('items_factura', 'id'), (SELECT MAX(id) FROM items_factura));
SELECT setval(pg_get_serial_sequence('servicios_rips', 'id'), (SELECT MAX(id) FROM servicios_rips));
SELECT setval(pg_get_serial_sequence('soportes_factura', 'id'), (SELECT MAX(id) FROM soportes_factura));
SELECT setval(pg_get_serial_sequence('hallazgos', 'id'), (SELECT MAX(id) FROM hallazgos));

COMMIT;
