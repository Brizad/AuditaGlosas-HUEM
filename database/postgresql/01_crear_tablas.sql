-- AuditaGlosas HUEM · Creación de tablas, relaciones, índices y restricciones
-- Motor: PostgreSQL 14 o superior
-- Generado con: python -m scripts.exportar_sql (desde backend/)
-- Datos 100 % sintéticos: no hay información personal real (Ley 1581 de 2012).

CREATE TABLE eps (
	id SERIAL NOT NULL, 
	codigo VARCHAR(30) NOT NULL, 
	nombre VARCHAR(120) NOT NULL, 
	PRIMARY KEY (id)
);

CREATE UNIQUE INDEX ix_eps_codigo ON eps (codigo);

CREATE TABLE lotes (
	id SERIAL NOT NULL, 
	nombre VARCHAR(120) NOT NULL, 
	tipo VARCHAR(20) NOT NULL, 
	periodo VARCHAR(7) NOT NULL, 
	estado VARCHAR(20) NOT NULL, 
	fecha_carga TIMESTAMP WITHOUT TIME ZONE NOT NULL, 
	fecha_validacion TIMESTAMP WITHOUT TIME ZONE, 
	PRIMARY KEY (id)
);

CREATE INDEX ix_lotes_periodo ON lotes (periodo);

CREATE TABLE reglas (
	codigo VARCHAR(10) NOT NULL, 
	nombre VARCHAR(120) NOT NULL, 
	grupo VARCHAR(2) NOT NULL, 
	descripcion TEXT NOT NULL, 
	activa BOOLEAN NOT NULL, 
	PRIMARY KEY (codigo)
);


CREATE TABLE servicios_catalogo (
	codigo VARCHAR(20) NOT NULL, 
	descripcion VARCHAR(200) NOT NULL, 
	tipo VARCHAR(30) NOT NULL, 
	PRIMARY KEY (codigo)
);


CREATE TABLE soportes_requeridos (
	id SERIAL NOT NULL, 
	tipo_servicio VARCHAR(30) NOT NULL, 
	nombre_soporte VARCHAR(120) NOT NULL, 
	PRIMARY KEY (id), 
	CONSTRAINT uq_soporte_tipo_nombre UNIQUE (tipo_servicio, nombre_soporte)
);

CREATE INDEX ix_soportes_requeridos_tipo_servicio ON soportes_requeridos (tipo_servicio);

CREATE TABLE autorizaciones_requeridas (
	id SERIAL NOT NULL, 
	eps_id INTEGER NOT NULL, 
	codigo_servicio VARCHAR(20) NOT NULL, 
	PRIMARY KEY (id), 
	CONSTRAINT uq_autorizacion_eps_servicio UNIQUE (eps_id, codigo_servicio), 
	FOREIGN KEY(eps_id) REFERENCES eps (id) ON DELETE CASCADE
);

CREATE INDEX ix_autorizaciones_requeridas_eps_id ON autorizaciones_requeridas (eps_id);

CREATE TABLE facturas (
	id SERIAL NOT NULL, 
	lote_id INTEGER NOT NULL, 
	eps_id INTEGER NOT NULL, 
	num_factura VARCHAR(40) NOT NULL, 
	fecha_expedicion DATE, 
	valor_total NUMERIC(14, 2) NOT NULL, 
	rips_num_factura VARCHAR(40), 
	estado VARCHAR(20) NOT NULL, 
	valor_en_riesgo NUMERIC(14, 2) NOT NULL, 
	PRIMARY KEY (id), 
	CONSTRAINT uq_factura_lote_numero UNIQUE (lote_id, num_factura), 
	FOREIGN KEY(lote_id) REFERENCES lotes (id) ON DELETE CASCADE, 
	FOREIGN KEY(eps_id) REFERENCES eps (id)
);

CREATE INDEX ix_facturas_eps_id ON facturas (eps_id);
CREATE INDEX ix_facturas_lote_id ON facturas (lote_id);

CREATE TABLE tarifas (
	id SERIAL NOT NULL, 
	eps_id INTEGER NOT NULL, 
	codigo_servicio VARCHAR(20) NOT NULL, 
	valor NUMERIC(14, 2) NOT NULL, 
	PRIMARY KEY (id), 
	CONSTRAINT uq_tarifa_eps_servicio UNIQUE (eps_id, codigo_servicio), 
	FOREIGN KEY(eps_id) REFERENCES eps (id) ON DELETE CASCADE
);

CREATE INDEX ix_tarifas_eps_id ON tarifas (eps_id);

CREATE TABLE hallazgos (
	id SERIAL NOT NULL, 
	factura_id INTEGER NOT NULL, 
	regla_codigo VARCHAR(10) NOT NULL, 
	grupo VARCHAR(2) NOT NULL, 
	titulo VARCHAR(200) NOT NULL, 
	detalle TEXT NOT NULL, 
	valor_en_riesgo NUMERIC(14, 2) NOT NULL, 
	PRIMARY KEY (id), 
	FOREIGN KEY(factura_id) REFERENCES facturas (id) ON DELETE CASCADE, 
	FOREIGN KEY(regla_codigo) REFERENCES reglas (codigo)
);

CREATE INDEX ix_hallazgos_factura_id ON hallazgos (factura_id);
CREATE INDEX ix_hallazgos_grupo ON hallazgos (grupo);
CREATE INDEX ix_hallazgos_regla_codigo ON hallazgos (regla_codigo);

CREATE TABLE items_factura (
	id SERIAL NOT NULL, 
	factura_id INTEGER NOT NULL, 
	codigo VARCHAR(20) NOT NULL, 
	cantidad NUMERIC(14, 2) NOT NULL, 
	valor_unitario NUMERIC(14, 2) NOT NULL, 
	PRIMARY KEY (id), 
	FOREIGN KEY(factura_id) REFERENCES facturas (id) ON DELETE CASCADE
);

CREATE INDEX ix_items_factura_factura_id ON items_factura (factura_id);

CREATE TABLE servicios_rips (
	id SERIAL NOT NULL, 
	factura_id INTEGER NOT NULL, 
	clase VARCHAR(20) NOT NULL, 
	codigo VARCHAR(20) NOT NULL, 
	nombre VARCHAR(200), 
	cantidad NUMERIC(14, 2) NOT NULL, 
	valor_unitario NUMERIC(14, 2) NOT NULL, 
	valor_servicio NUMERIC(14, 2) NOT NULL, 
	num_autorizacion VARCHAR(40), 
	indice_usuario INTEGER NOT NULL, 
	PRIMARY KEY (id), 
	FOREIGN KEY(factura_id) REFERENCES facturas (id) ON DELETE CASCADE
);

CREATE INDEX ix_servicios_rips_factura_id ON servicios_rips (factura_id);

CREATE TABLE soportes_factura (
	id SERIAL NOT NULL, 
	factura_id INTEGER NOT NULL, 
	nombre VARCHAR(120) NOT NULL, 
	PRIMARY KEY (id), 
	FOREIGN KEY(factura_id) REFERENCES facturas (id) ON DELETE CASCADE
);

CREATE INDEX ix_soportes_factura_factura_id ON soportes_factura (factura_id);

