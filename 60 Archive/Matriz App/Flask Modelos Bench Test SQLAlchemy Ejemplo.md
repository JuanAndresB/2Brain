---
type: concept
status: done
created: 2026-04-11
updated: 2026-12-23
up:
  - "[[Matriz App - Indice]]"
tags:
  - matriz-app
  - archivo
---

# Configuración de logging

from flask import Flask, jsonify, request, abort
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
import logging

app = Flask(__name__)
CORS(app)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


logging.basicConfig(filename='app.log', level=logging.INFO)

class Bench(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)
    description = db.Column(db.Text)
    max_capacity = db.Column(db.Float)
    precision = db.Column(db.Float)
    year_of_manufacture = db.Column(db.Integer)
    hours_of_use = db.Column(db.Integer)
    operating_temperature = db.Column(db.Float)
    max_humidity = db.Column(db.Float)
    max_pressure = db.Column(db.Float)
    voltage = db.Column(db.Integer)
    amperage = db.Column(db.Float)
    weight = db.Column(db.Float)
    height = db.Column(db.Float)
    width = db.Column(db.Float)
    depth = db.Column(db.Float)
    cooling_capacity = db.Column(db.Float)
    noise_level = db.Column(db.Float)
    warm_up_time = db.Column(db.Integer)
    cycles_per_hour = db.Column(db.Integer)
    torque_precision = db.Column(db.Float)
    rpm_range = db.Column(db.Integer)
    load_capacity = db.Column(db.Float)
    fuel_type = db.Column(db.String(50))
    control_system = db.Column(db.String(50))
    certification = db.Column(db.String(50))
    manufacturer = db.Column(db.String(50))
    country_of_origin = db.Column(db.String(50))
    warranty = db.Column(db.Integer)
    remote_support = db.Column(db.String(3))

class Test(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)
    description = db.Column(db.Text)
    duration = db.Column(db.Integer)
    initial_temperature = db.Column(db.Float)
    max_temperature = db.Column(db.Float)
    oil_pressure = db.Column(db.Float)
    revolutions_per_minute = db.Column(db.Integer)
    max_load = db.Column(db.Float)
    fuel_consumption = db.Column(db.Float)
    co2_emissions = db.Column(db.Float)
    noise_level = db.Column(db.Float)
    max_vibration = db.Column(db.Float)
    warm_up_time = db.Column(db.Integer)
    repetition_cycles = db.Column(db.Integer)
    required_precision = db.Column(db.Float)
    fuel_type = db.Column(db.String(50))
    stress_level = db.Column(db.String(50))
    environmental_condition = db.Column(db.String(50))
    required_certification = db.Column(db.String(50))
    safety_level = db.Column(db.String(50))

class CapabilityMatrix(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    bench_id = db.Column(db.Integer, db.ForeignKey('bench.id'), nullable=False)
    test_id = db.Column(db.Integer, db.ForeignKey('test.id'), nullable=False)
    capability_value = db.Column(db.Integer, nullable=False)

    bench = db.relationship('Bench', backref=db.backref('capabilities', lazy=True))
    test = db.relationship('Test', backref=db.backref('capabilities', lazy=True))

@app.route('/')
def home():
    return "Backend is running. Visit /api/benches, /api/tests, or /api/capability_matrix to see the data."

# 1. Paginación
@app.route('/api/benches')
def get_benches():
    logging.info('Fetching benches with pagination')
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    benches = Bench.query.paginate(page=page, per_page=per_page, error_out=False)
    return jsonify({
        'benches': [{column.name: getattr(b, column.name) for column in b.__table__.columns} for b in benches.items],
        'total': benches.total,
        'pages': benches.pages,
        'current_page': page
    })

# 2. Filtrado y Búsqueda
@app.route('/api/benches/search')
def search_benches():
    logging.info('Searching benches')
    query = request.args.get('q', '')
    benches = Bench.query.filter(Bench.name.contains(query) | Bench.description.contains(query)).all()
    return jsonify([{column.name: getattr(b, column.name) for column in b.__table__.columns} for b in benches])

# 3. Endpoints para elementos individuales
@app.route('/api/benches/<int:id>')
def get_bench(id):
    logging.info(f'Fetching bench with id {id}')
    bench = Bench.query.get_or_404(id)
    return jsonify({column.name: getattr(bench, column.name) for column in bench.__table__.columns})

# 4. Manejo de errores más robusto
@app.errorhandler(404)
def resource_not_found(e):
    logging.error(f'Resource not found: {str(e)}')
    return jsonify(error=str(e)), 404

@app.errorhandler(500)
def internal_server_error(e):
    logging.error(f'Internal server error: {str(e)}')
    return jsonify(error="An internal server error occurred"), 500

# 8. Endpoints para operaciones CRUD completas
@app.route('/api/benches', methods=['POST'])
def create_bench():
    logging.info('Creating new bench')
    data = request.json
    new_bench = Bench(**data)
    db.session.add(new_bench)
    db.session.commit()
    return jsonify({column.name: getattr(new_bench, column.name) for column in new_bench.__table__.columns}), 201

@app.route('/api/benches/<int:id>', methods=['PUT'])
def update_bench(id):
    logging.info(f'Updating bench with id {id}')
    bench = Bench.query.get_or_404(id)
    data = request.json
    for key, value in data.items():
        setattr(bench, key, value)
    db.session.commit()
    return jsonify({column.name: getattr(bench, column.name) for column in bench.__table__.columns})

@app.route('/api/benches/<int:id>', methods=['DELETE'])
def delete_bench(id):
    logging.info(f'Deleting bench with id {id}')
    bench = Bench.query.get_or_404(id)
    db.session.delete(bench)
    db.session.commit()
    return '', 204

# Rutas existentes para tests y capability_matrix
@app.route('/api/tests')
def get_tests():
    logging.info('Fetching all tests')
    tests = Test.query.all()
    return jsonify([{column.name: getattr(t, column.name) for column in t.__table__.columns} for t in tests])

@app.route('/api/capability_matrix')
def get_capability_matrix():
    logging.info('Fetching capability matrix')
    matrix = CapabilityMatrix.query.all()
    return jsonify([{
        'id': m.id,
        'bench_id': m.bench_id,
        'test_id': m.test_id,
        'capability_value': m.capability_value
    } for m in matrix])

if __name__ == '__main__':
    app.run(debug=True)
