CREATE TABLE entries (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    category TEXT NOT NULL,
    value DOUBLE PRECISION NOT NULL CHECK (value > 0),
    unit TEXT NOT NULL CHECK (unit IN ('minutes', 'reps', 'km', 'pages', 'liters', 'steps')),
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
