<form action="" method="POST">  
Name : <input type="text" name="name">
Email: <input type="email" name="email">
<input type="submit">
</form>

<?php
$servername = "localhost";
$username = "root";
$password = "";
$dbname = "SPuser";

$conn = new mysqli($servername, $username, $password);

if ($conn->connect_error) {
    die("Failed to connect: " . $conn->connect_error);
} else {
    echo "Database connected successfully<br>";
}

// Create Database
$sql = "CREATE DATABASE IF NOT EXISTS $dbname";

if ($conn->query($sql) === TRUE) {
    echo "Database created successfully<br>";
} else {
    echo "Error creating database: " . $conn->error;
}

// Select Database
$conn->select_db($dbname);

// Create Table
$sql = "CREATE TABLE IF NOT EXISTS customer (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(60) NOT NULL,
    email VARCHAR(100) NOT NULL
)";

if ($conn->query($sql) === TRUE) {
    echo "Table created successfully<br>";
} else {
    echo "Error creating table: " . $conn->error;
}


//for form 
if ($_SERVER["REQUEST_METHOD"] == "POST") {
    $name = $_POST["name"];
    $email = $_POST["email"];

    $stmt = $conn->prepare("INSERT INTO customer (name, email) VALUES (?, ?)");
    $stmt->bind_param("ss", $name, $email);

    if ($stmt->execute()) {
        echo "Form submitted successfully";
    } else {    
        echo "Error during form submission: " . $stmt->error;
    }

    $stmt->close();
}

$conn->close(); 
?>