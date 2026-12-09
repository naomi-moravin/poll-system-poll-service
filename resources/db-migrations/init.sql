DROP TABLE IF EXISTS user_answer;
DROP TABLE IF EXISTS question;

CREATE TABLE question(
    id INT(11) NOT NULL AUTO_INCREMENT,
    title VARCHAR(500) NOT NULL,
    first_option VARCHAR(300) NOT NULL,
    second_option VARCHAR(300) NOT NULL,
    third_option VARCHAR(300) NOT NULL,
    fourth_option VARCHAR(300) NOT NULL,
    PRIMARY KEY (id)
);

CREATE TABLE user_answer(
    id INT(11) NOT NULL AUTO_INCREMENT,
    user_id INT(11) NOT NULL,
    question_id INT(11) NOT NULL,
    option_number INT(11) NOT NULL,
    PRIMARY KEY (id),
    FOREIGN KEY (question_id) REFERENCES question(id)
);

INSERT INTO question (title, first_option, second_option, third_option, fourth_option)
VALUES ('Between the following, what do you most love to do?', 'Watch TV', 'Play the computer', 'Hanging out with friends', 'Travel the world');

INSERT INTO question (title, first_option, second_option, third_option, fourth_option)
VALUES ('Where is your preferred place to travel?', 'USA', 'France', 'South America', 'Thailand');
