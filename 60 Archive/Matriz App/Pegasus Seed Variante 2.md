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

# Seed Pegasus (variante 2)

from app import app, db, Bench, Test, CapabilityMatrix

def create_bench(index):
    bench_types = ['Power', 'Emissions', 'Durability', 'Vibration', 'Temperature']
    bench_type = bench_types[index % len(bench_types)]
    return Bench(
        name=f"{bench_type} Bench {index}",
        description=f"Test bench for {bench_type.lower()} measurements",
        max_capacity=1000 + (index * 10),
        precision=0.1 + (index * 0.01),
        year_of_manufacture=2000 + (index % 23),
        hours_of_use=1000 + (index * 100),
        operating_temperature=20 + (index % 5),
        max_humidity=50 + (index % 30),
        max_pressure=1 + (index * 0.1),
        voltage=220 + (index % 3) * 110,
        amperage=10 + (index % 5),
        weight=500 + (index * 50),
        height=150 + (index % 50),
        width=100 + (index % 30),
        depth=200 + (index % 40),
        cooling_capacity=5000 + (index * 100),
        noise_level=60 + (index % 20),
        warm_up_time=10 + (index % 10),
        cycles_per_hour=100 + (index * 5),
        torque_precision=0.5 + (index * 0.05),
        rpm_range=10000 + (index * 100),
        load_capacity=1000 + (index * 50),
        fuel_type=['Gasoline', 'Diesel', 'Electric', 'Hybrid'][index % 4],
        control_system=['Analog', 'Digital', 'Hybrid'][index % 3],
        certification=['ISO 9001', 'ISO 14001', 'OHSAS 18001'][index % 3],
        manufacturer=['ABB', 'Siemens', 'Bosch', 'Honeywell', 'Emerson'][index % 5],
        country_of_origin=['Germany', 'Japan', 'USA', 'China', 'Italy'][index % 5],
        warranty=1 + (index % 5),
        remote_support=['Yes', 'No'][index % 2]
    )

def create_test(index):
    test_types = ['Power', 'Torque', 'Emissions', 'Consumption', 'Durability', 'Vibration', 'Temperature', 'Cold Start']
    test_type = test_types[index % len(test_types)]
    return Test(
        name=f"{test_type} Test {index}",
        description=f"Test to measure engine {test_type.lower()}",
        duration=30 + (index * 5),
        initial_temperature=20 + (index % 10),
        max_temperature=80 + (index % 20),
        oil_pressure=2 + (index * 0.1),
        revolutions_per_minute=1000 + (index * 100),
        max_load=100 + (index * 10),
        fuel_consumption=5 + (index * 0.5),
        co2_emissions=100 + (index * 5),
        noise_level=70 + (index % 15),
        max_vibration=0.5 + (index * 0.05),
        warm_up_time=5 + (index % 5),
        repetition_cycles=10 + (index % 5),
        required_precision=0.1 + (index * 0.01),
        fuel_type=['Gasoline', 'Diesel', 'Electric', 'Hybrid'][index % 4],
        stress_level=['Low', 'Medium', 'High', 'Extreme'][index % 4],
        environmental_condition=['Normal', 'Cold', 'Hot', 'Humid'][index % 4],
        required_certification=['ISO 9001', 'ISO 14001', 'OHSAS 18001'][index % 3],
        safety_level=['Low', 'Medium', 'High'][index % 3]
    )

def seed_database():
    with app.app_context():
        db.drop_all()
        db.create_all()

        # Create 150 Benches
        benches = [create_bench(i) for i in range(1, 151)]
        db.session.add_all(benches)
        print(f"Created {len(benches)} test benches")

        # Create 200 Tests
        tests = [create_test(i) for i in range(1, 201)]
        db.session.add_all(tests)
        print(f"Created {len(tests)} tests")

        db.session.commit()

        # Create CapabilityMatrix
        matrix_entries = []
        for bench in benches:
            for test in tests:
                # Determine compatibility based on bench and test types
                if bench.name.split()[0] == test.name.split()[0]:
                    capability_value = 5  # High compatibility for matching types
                elif bench.name.split()[0] in test.name or test.name.split()[0] in bench.name:
                    capability_value = 4  # Good compatibility for related types
                else:
                    capability_value = 1 + (hash(bench.name + test.name) % 3)  # Low to medium compatibility for others

                capability = CapabilityMatrix(
                    bench_id=bench.id,
                    test_id=test.id,
                    capability_value=capability_value
                )
                matrix_entries.append(capability)
        
        db.session.add_all(matrix_entries)
        print(f"Created {len(matrix_entries)} capability matrix entries")

        db.session.commit()
        print("Database successfully populated.")

if __name__ == '__main__':
    seed_database()
