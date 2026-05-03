-- ================= DRIVERS =================
CREATE TABLE drivers (
    driver_id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    nationality VARCHAR(50),
    date_of_birth DATE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ================= CONSTRUCTORS =================
CREATE TABLE constructors (
    constructor_id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    nationality VARCHAR(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ================= RACES =================
CREATE TABLE races (
    race_id SERIAL PRIMARY KEY,
    season INT NOT NULL,
    round INT NOT NULL,
    circuit_name VARCHAR(100),
    date DATE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ================= RESULTS (CORE TABLE) =================
CREATE TABLE results (
    result_id SERIAL PRIMARY KEY,

    race_id INT NOT NULL,
    driver_id INT NOT NULL,
    constructor_id INT NOT NULL,

    grid_position INT,
    finishing_position INT,
    points FLOAT,
    laps_completed INT,
    status VARCHAR(50),

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    -- FOREIGN KEYS
    FOREIGN KEY (race_id) REFERENCES races(race_id),
    FOREIGN KEY (driver_id) REFERENCES drivers(driver_id),
    FOREIGN KEY (constructor_id) REFERENCES constructors(constructor_id)
);
CREATE TABLE qualifying (
    qualifying_id SERIAL PRIMARY KEY,

    race_id INT NOT NULL,
    driver_id INT NOT NULL,
    constructor_id INT NOT NULL,

    position INT,
    q1 TEXT,
    q2 TEXT,
    q3 TEXT,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (race_id) REFERENCES races(race_id),
    FOREIGN KEY (driver_id) REFERENCES drivers(driver_id),
    FOREIGN KEY (constructor_id) REFERENCES constructors(constructor_id)
);
CREATE TABLE status (
    status_id INT PRIMARY KEY,
    status_text TEXT
);
CREATE TABLE constructor_results (
    constructor_results_id INT PRIMARY KEY,
    race_id INT,
    constructor_id INT,
    points FLOAT,
    status VARCHAR(50)
);
CREATE TABLE driver_standings (
    driver_standings_id INT PRIMARY KEY,
    race_id INT,
    driver_id INT,
    points FLOAT,
    position INT,
    positionText VARCHAR(10),
    wins INT
);
CREATE TABLE constructor_standings (
    constructor_standings_id INT PRIMARY KEY,
    race_id INT,
    constructor_id INT,
    points FLOAT,
    position INT,
    positionText VARCHAR(10),
    wins INT
);