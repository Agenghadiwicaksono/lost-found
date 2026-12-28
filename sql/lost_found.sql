-- phpMyAdmin SQL Dump
-- version 5.2.3
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Dec 28, 2026 at 11:50 AM
-- Server version: 10.11.16-MariaDB
-- PHP Version: 8.5.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `lost_found`
--

-- --------------------------------------------------------

--
-- Table structure for table `items`
--

CREATE TABLE `items` (
  `id` int(11) NOT NULL,
  `item_name` varchar(255) NOT NULL,
  `category` varchar(100) NOT NULL,
  `description` text DEFAULT NULL,
  `item_type` enum('lost','found') NOT NULL,
  `person_name` varchar(255) NOT NULL,
  `location` varchar(255) NOT NULL,
  `image` varchar(255) DEFAULT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `items`
--

INSERT INTO `items` (`id`, `item_name`, `category`, `description`, `item_type`, `person_name`, `location`, `image`, `created_at`) VALUES
(1, 'Macbook M1 Pro', 'Elektronik', 'Sebuah laptop macbook M1 Pro yang masih baru punya saya hilang', 'lost', 'Higanbana', 'Ruang GU', 'WhatsApp_Image_2026-12-24_at_20.43.49_2.jpeg', '2026-12-27 11:11:26'),
(4, 'strika', 'Elektronik', 'barang tersebut berada disamping tong sampah dalam keadaan masih layak pakai.', 'found', 'joko', 'Gedung A, Lantai 5', 'S8d20dbd2caea469fbbc136e4f1a2bf955.jpg_720x720q80.jpg', '2026-12-28 06:46:00'),
(5, 'Tumbler', 'Peralatan', 'Barang tersebut berwarna hitam serta tutupnya berwarna putih dan ditemukan di bawah meja dengan kondisi masih terisi air penuh', 'found', 'pandu', 'TA 12.4', 'id-11134207-7rbkc-m9fo6n7laee6b3.jpg', '2026-12-28 10:42:40'),
(6, 'HP Infinix Note 50 Pro', 'Elektronik', 'HP tersebut berwarna silver tanpa casing dan wallpaper lock screennya gambar burung berwarna abu-abu(album Doves Hindia).', 'lost', 'anton', 'TA 12.4', 'infinix-note-50-pro-1744249568812_169.jpeg', '2026-12-28 10:47:44');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `items`
--
ALTER TABLE `items`
  ADD PRIMARY KEY (`id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `items`
--
ALTER TABLE `items`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=7;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
