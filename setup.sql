CREATE DATABASE SwimStats;

USE SwimStats;

CREATE TABLE TEAM (
    team_id INT AUTO_INCREMENT PRIMARY KEY,
    team_name VARCHAR(100) NOT NULL,
    location VARCHAR(100)
);

CREATE TABLE Swimmer (
    swimmer_id INT AUTO_INCREMENT PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    date_of_birth DATE,
    gender VARCHAR(20)
);

CREATE TABLE Coach (
    coach_id INT AUTO_INCREMENT PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    email VARCHAR(100) UNIQUE
);

CREATE TABLE TeamSwimmer (
    team_id INT,
    swimmer_id INT,
    PRIMARY KEY (team_id, swimmer_id),
    FOREIGN KEY (team_id) REFERENCES Team(team_id),
    FOREIGN KEY (swimmer_id) REFERENCES Swimmer(swimmer_id)
);

CREATE TABLE TeamCoach (
    team_id INT,
    coach_id INT,
    PRIMARY KEY (team_id, coach_id),
    FOREIGN KEY (team_id) REFERENCES Team(team_id),
    FOREIGN KEY (coach_id) REFERENCES Coach(coach_id)
);


CREATE TABLE Meet (
    meet_id INT AUTO_INCREMENT PRIMARY KEY,
    meet_name VARCHAR(100) NOT NULL,
    location VARCHAR(100),
    start_date DATE NOT NULL,
    end_date DATE NOT NULL
);

CREATE TABLE SwimEvent (
    event_id INT AUTO_INCREMENT PRIMARY KEY,
    event_name VARCHAR(50) NOT NULL,
    distance_yards INT NOT NULL,
    stroke VARCHAR(20) NOT NULL
);

CREATE TABLE SwimResult (
    result_id INT AUTO_INCREMENT PRIMARY KEY,
    swimmer_id INT NOT NULL,
    meet_id INT NOT NULL,
    event_id INT NOT NULL,
    time_seconds DECIMAL(7,2) NOT NULL,
    placement INT,
    round_type VARCHAR(20),
    FOREIGN KEY (swimmer_id) REFERENCES Swimmer(swimmer_id),
    FOREIGN KEY (meet_id) REFERENCES Meet(meet_id),
    FOREIGN KEY (event_id) REFERENCES SwimEvent(event_id)
);

INSERT INTO Team (team_id, team_name, location)
VALUES
(1, 'Georgia Tech Swimming', 'Atlanta, GA'),
(2, 'Atlanta Swim Club', 'Atlanta, GA'),
(3, 'Peachtree Aquatics', 'Marietta, GA');

INSERT INTO Swimmer (swimmer_id, first_name, last_name, date_of_birth, gender)
VALUES
(1, 'Alex', 'Morgan', '2004-03-15', 'Male'),
(2, 'Jordan', 'Lee', '2005-07-22', 'Female'),
(3, 'Taylor', 'Brooks', '2003-11-08', 'Male'),
(4, 'Riley', 'Carter', '2005-01-19', 'Female'),
(5, 'Casey', 'Miller', '2004-09-12', 'Male'),
(6, 'Avery', 'Davis', '2006-05-30', 'Female');

INSERT INTO Coach (coach_id, first_name, last_name, email)
VALUES
(1, 'Chris', 'Anderson', 'chris@example.com'),
(2, 'Morgan', 'Taylor', 'morgan@example.com'),
(3, 'Jamie', 'Wilson', 'jamie@example.com');

INSERT INTO TeamSwimmer (team_id, swimmer_id)
VALUES
(1, 1),
(1, 2),
(1, 3),
(2, 2),
(2, 4),
(2, 5),
(3, 5),
(3, 6);

INSERT INTO TeamCoach (team_id, coach_id)
VALUES
(1, 1),
(1, 2),
(2, 2),
(2, 3),
(3, 3);

INSERT INTO Meet (meet_id, meet_name, location, start_date, end_date)
VALUES
(1, 'Fall Invitational', 'Atlanta, GA', '2026-10-10', '2026-10-11'),
(2, 'Winter Championships', 'Athens, GA', '2026-11-14', '2026-11-15'),
(3, 'Georgia State Meet', 'Atlanta, GA', '2026-12-05', '2026-12-06');

INSERT INTO SwimEvent (event_id, event_name, distance_yards, stroke)
VALUES
(1, '50 Free', 50, 'Freestyle'),
(2, '100 Free', 100, 'Freestyle'),
(3, '200 Free', 200, 'Freestyle'),
(4, '100 Back', 100, 'Backstroke'),
(5, '100 Fly', 100, 'Butterfly'),
(6, '200 IM', 200, 'IM');

INSERT INTO SwimResult
    (result_id, swimmer_id, meet_id, event_id,
     time_seconds, placement, round_type)
VALUES
-- Alex Morgan
(1, 1, 1, 1, 21.85, 2, 'Finals'),
(2, 1, 2, 1, 21.62, 1, 'Finals'),
(3, 1, 3, 2, 47.90, 2, 'Finals'),
(19, 1, 1, 1, 21.50, 1, 'Finals'),

-- Jordan Lee
(4, 2, 1, 2, 55.20, 3, 'Finals'),
(5, 2, 2, 2, 54.80, 2, 'Finals'),
(6, 2, 3, 4, 63.40, 1, 'Finals'),

-- Taylor Brooks
(7, 3, 1, 3, 103.50, 2, 'Finals'),
(8, 3, 2, 3, 102.80, 1, 'Finals'),
(9, 3, 3, 5, 51.90, 2, 'Finals'),

-- Riley Carter
(10, 4, 1, 4, 64.20, 3, 'Finals'),
(11, 4, 2, 4, 63.70, 2, 'Finals'),
(12, 4, 3, 6, 138.50, 1, 'Finals'),

-- Casey Miller
(13, 5, 1, 1, 22.40, 3, 'Finals'),
(14, 5, 2, 2, 48.20, 3, 'Finals'),
(15, 5, 3, 1, 22.10, 2, 'Finals'),

-- Avery Davis
(16, 6, 1, 5, 58.40, 3, 'Finals'),
(17, 6, 2, 6, 145.00, 2, 'Finals'),
(18, 6, 3, 5, 57.90, 1, 'Finals');