-- MySQL dump 10.13  Distrib 8.0.42, for Win64 (x86_64)
--
-- Host: localhost    Database: hotel_booking_system
-- ------------------------------------------------------
-- Server version	8.0.42

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `bookings`
--

DROP TABLE IF EXISTS `bookings`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `bookings` (
  `id` int NOT NULL AUTO_INCREMENT,
  `user_id` int DEFAULT NULL,
  `room_id` int DEFAULT NULL,
  `check_in` date NOT NULL,
  `check_out` date NOT NULL,
  `status` varchar(20) DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `user_id` (`user_id`),
  KEY `room_id` (`room_id`),
  CONSTRAINT `bookings_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE,
  CONSTRAINT `bookings_ibfk_2` FOREIGN KEY (`room_id`) REFERENCES `rooms` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=33 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `bookings`
--

LOCK TABLES `bookings` WRITE;
/*!40000 ALTER TABLE `bookings` DISABLE KEYS */;
INSERT INTO `bookings` VALUES (1,1,1,'2025-07-25','2025-08-06','Approved','2025-07-24 13:09:25'),(2,1,1,'2025-07-25','2025-07-25','Disapproved','2025-07-24 13:12:02'),(3,1,1,'2025-07-25','2025-07-30','Approved','2025-07-24 13:13:38'),(4,1,1,'2025-07-25','2025-07-30','Approved','2025-07-24 13:14:26'),(5,1,1,'2025-07-25','2025-08-07','Disapproved','2025-07-24 13:15:14'),(6,1,1,'2025-07-25','2025-07-29','Disapproved','2025-07-24 13:17:05'),(7,1,1,'2025-07-25','2025-08-06','Approved','2025-07-24 13:27:12'),(8,1,1,'2025-07-25','2025-07-25','Disapproved','2025-07-24 13:28:37'),(9,5,1,'2025-07-27','2025-08-06','pending','2025-07-26 08:25:31'),(10,5,1,'2025-07-27','2025-08-06','pending','2025-07-26 08:26:36'),(11,5,1,'2025-07-27','2025-08-06','pending','2025-07-26 08:27:28'),(12,5,1,'2025-07-27','2025-08-06','Disapproved','2025-07-26 08:28:06'),(13,5,1,'2025-07-27','2025-08-27','Approved','2025-07-26 08:28:26'),(14,1,1,'2025-07-27','2025-08-14','Disapproved','2025-07-26 08:29:43'),(15,1,1,'2025-07-31','2025-08-05','Approved','2025-07-26 09:21:37'),(16,3,1,'2025-07-27','2025-07-27','Pending','2025-07-26 09:26:54'),(17,3,1,'2025-07-27','2025-07-27','Pending','2025-07-26 09:27:46'),(18,1,1,'2025-07-27','2025-07-30','Pending','2025-07-26 09:39:14'),(19,1,1,'2025-07-29','2025-08-06','Pending','2025-07-26 09:45:06'),(20,1,1,'2025-07-27','2025-08-13','Pending','2025-07-26 09:48:43'),(21,1,1,'2025-07-28','2025-08-08','Pending','2025-07-26 09:56:38'),(22,2,1,'2025-07-27','2025-08-13','Approved','2025-07-26 10:54:10'),(23,6,1,'2025-07-29','2025-08-09','Approved','2025-07-28 07:15:12'),(24,1,1,'2025-07-29','2025-07-29','Pending','2025-07-28 08:08:25'),(25,1,1,'2025-07-29','2025-08-06','Pending','2025-07-28 09:10:52'),(26,1,1,'2025-07-29','2025-08-06','Pending','2025-07-28 09:11:09'),(27,1,1,'2025-07-29','2025-08-06','Pending','2025-07-28 09:12:01'),(28,1,1,'2025-07-29','2025-08-06','Pending','2025-07-28 09:12:41'),(29,1,1,'2025-07-29','2025-08-06','Pending','2025-07-28 09:13:42'),(30,7,1,'2025-07-29','2025-08-07','Pending','2025-07-28 09:23:26'),(31,7,1,'2025-07-29','2025-08-07','Pending','2025-07-28 09:25:25'),(32,8,1,'2025-07-29','2025-07-29','Approved','2025-07-28 09:26:52');
/*!40000 ALTER TABLE `bookings` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `feedback`
--

DROP TABLE IF EXISTS `feedback`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `feedback` (
  `id` int NOT NULL AUTO_INCREMENT,
  `user_id` int DEFAULT NULL,
  `message` text,
  `rating` int DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `user_id` (`user_id`),
  CONSTRAINT `feedback_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE SET NULL,
  CONSTRAINT `feedback_chk_1` CHECK (((`rating` >= 1) and (`rating` <= 5)))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `feedback`
--

LOCK TABLES `feedback` WRITE;
/*!40000 ALTER TABLE `feedback` DISABLE KEYS */;
/*!40000 ALTER TABLE `feedback` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `inquiries`
--

DROP TABLE IF EXISTS `inquiries`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `inquiries` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(100) DEFAULT NULL,
  `email` varchar(100) DEFAULT NULL,
  `message` text,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `inquiries`
--

LOCK TABLES `inquiries` WRITE;
/*!40000 ALTER TABLE `inquiries` DISABLE KEYS */;
/*!40000 ALTER TABLE `inquiries` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `rooms`
--

DROP TABLE IF EXISTS `rooms`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `rooms` (
  `id` int NOT NULL AUTO_INCREMENT,
  `room_number` varchar(10) NOT NULL,
  `room_type` varchar(50) NOT NULL,
  `price` decimal(10,2) NOT NULL,
  `is_available` tinyint(1) DEFAULT '1',
  `description` text,
  `room_image` varchar(255) DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `status` varchar(50) DEFAULT 'available',
  PRIMARY KEY (`id`),
  UNIQUE KEY `room_number` (`room_number`)
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `rooms`
--

LOCK TABLES `rooms` WRITE;
/*!40000 ALTER TABLE `rooms` DISABLE KEYS */;
INSERT INTO `rooms` VALUES (1,'101','Single',5000.00,0,'Spacious deluxe room with king bed','images/room1.jpg','2025-07-24 11:05:47','Available'),(3,'102','Double',5000.00,1,NULL,NULL,'2025-07-24 19:14:01','Available'),(4,'103','Single',500.00,1,NULL,NULL,'2025-07-24 19:31:10','Available');
/*!40000 ALTER TABLE `rooms` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `sliders`
--

DROP TABLE IF EXISTS `sliders`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `sliders` (
  `id` int NOT NULL AUTO_INCREMENT,
  `image_url` varchar(255) DEFAULT NULL,
  `title` varchar(100) DEFAULT NULL,
  `description` text,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `sliders`
--

LOCK TABLES `sliders` WRITE;
/*!40000 ALTER TABLE `sliders` DISABLE KEYS */;
/*!40000 ALTER TABLE `sliders` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `users`
--

DROP TABLE IF EXISTS `users`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `users` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(100) NOT NULL,
  `email` varchar(100) NOT NULL,
  `password` varchar(255) NOT NULL,
  `phone` varchar(20) DEFAULT NULL,
  `role` enum('admin','user') DEFAULT 'user',
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `email` (`email`)
) ENGINE=InnoDB AUTO_INCREMENT=9 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `users`
--

LOCK TABLES `users` WRITE;
/*!40000 ALTER TABLE `users` DISABLE KEYS */;
INSERT INTO `users` VALUES (1,'Davies Adetomiwa Adetoro','adetorodavies@gmail.com','scrypt:32768:8:1$lgSlP4nd67hNbiMG$7858920bf3db4630ddb19d73dff8fb5498ec51fb5ace098ce46d010cb92e3345ba554d5c4b3c8220a57642bffd5cb2a20618b745aa7019d05fb36cc28d982440','09137136957','user','2025-07-23 19:44:47'),(2,'sunday adetoro','sundayadetoro@gmail.com','scrypt:32768:8:1$R7GVBolMeQJtECVT$a8b1820001efbc7c3bdddb7c9fa38aa97130ef9b1bed783bb5b6b28d4c590be744619ce9d8468c230344e087ebf804b6309762347c914f538eb3b0ace2790400',NULL,'user','2025-07-23 22:00:39'),(3,'admin','admin@gmail.com','scrypt:32768:8:1$5PKK187TvCDCBL9w$518a16ce7d35c95aed5aa762feda1f7caa048f462c992e8713170d5f319c978fa3589194877775ae05a49a117a4a838e50c3045f9dbd16b4bfb8de951572790a',NULL,'admin','2025-07-24 13:33:13'),(5,'jolamade','jolamade@gmail.com','scrypt:32768:8:1$YNyPJviswIEjTI9X$2c1965460395551c2dce422c27c6e1b5dd18640d152eeb182790578906e21451293b88a314bcc1b4343ef2988c633e40c72e00e22764a40f6926fd234c21c402',NULL,'user','2025-07-24 20:13:19'),(6,'olubisi','olubisi@gmail.com','scrypt:32768:8:1$vYGwq5oAnSElYezA$5db7ae3d1ddb0002958c7e83037fa53bb853e29d45a13e7eba4b5492a0db13f330e4579c5f3150282d41cb3798c439d8616b4a81de1dc4e11f32fa9f1f64e364',NULL,'user','2025-07-28 07:13:57'),(7,'john','john@gmail.com','scrypt:32768:8:1$mxDfqOqEdKgfZ1sG$8b033ef63a70f637f06ef030474287c550b59951e6b1fcd0be7f1f6dc387dfcbfec18482d61ee1593695eb46f6c2b108c3b9b4d091bd5933b72e1c903d6552ab',NULL,'user','2025-07-28 09:22:59'),(8,'john doe','doe@gmail.com','scrypt:32768:8:1$8IaQeuutBcTbqsZR$5604d054c6f98169191ecfa914a3f8514b30542d57f10713fe4aaf1a97f38dcf3da6c523baadb143bf6c8388e5ecfe61ebbab0dac1bf157896b760b44718ef4e',NULL,'user','2025-07-28 09:26:30');
/*!40000 ALTER TABLE `users` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2025-07-29 17:41:46
