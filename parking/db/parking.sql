-- phpMyAdmin SQL Dump
-- version 4.0.4
-- http://www.phpmyadmin.net
--
-- Host: localhost
-- Generation Time: Oct 29, 2024 at 10:00 AM
-- Server version: 5.6.12-log
-- PHP Version: 5.4.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8 */;

--
-- Database: `parking`
--
CREATE DATABASE IF NOT EXISTS `parking` DEFAULT CHARACTER SET latin1 COLLATE latin1_swedish_ci;
USE `parking`;

-- --------------------------------------------------------

--
-- Table structure for table `parking`
--

CREATE TABLE IF NOT EXISTS `parking` (
  `uname` text NOT NULL,
  `vtype` text NOT NULL,
  `vnumber` text NOT NULL,
  `rows` int(11) NOT NULL,
  `cols` int(11) NOT NULL,
  `hours` int(11) NOT NULL,
  `payment` int(11) NOT NULL,
  `status` text NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `parking`
--

INSERT INTO `parking` (`uname`, `vtype`, `vnumber`, `rows`, `cols`, `hours`, `payment`, `status`) VALUES
('ramya', 'Bike', '123', 1, 2, 3, 100, 'paid'),
('kavin', 'Car', 'TN001', 2, 2, 3, 150, 'paid');

-- --------------------------------------------------------

--
-- Table structure for table `payment`
--

CREATE TABLE IF NOT EXISTS `payment` (
  `uname` text,
  `vtype` text,
  `vnumber` text,
  `hours` int(11) DEFAULT NULL,
  `payment` int(11) DEFAULT NULL,
  `ptype` text,
  `cnumber` text,
  `pdate` date DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `payment`
--

INSERT INTO `payment` (`uname`, `vtype`, `vnumber`, `hours`, `payment`, `ptype`, `cnumber`, `pdate`) VALUES
('kavin', 'Car', 'TN001', 3, 150, 'Credit Card', '12345', '2024-10-29'),
('ramya', 'Bike', '123', 3, 100, 'Credit Card', '23456', '2024-10-29');

-- --------------------------------------------------------

--
-- Table structure for table `user`
--

CREATE TABLE IF NOT EXISTS `user` (
  `uname` text NOT NULL,
  `addr` text NOT NULL,
  `city` text NOT NULL,
  `mno` text NOT NULL,
  `emailid` text NOT NULL,
  `pwd` text NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `user`
--

INSERT INTO `user` (`uname`, `addr`, `city`, `mno`, `emailid`, `pwd`) VALUES
('john', 'john cottage', 'Madurai', '982734343', 'jo@gmail.com', 'jo'),
('raj', 'raj cottage', 'Madurai', '982734343', 'raj@gmail.com', 'raj'),
('ramya', 'x', 'Madurai', '982734343', 'ramya@gmail.com', 'r'),
('kavin', 'kavin cottage', 'Madurai', '982734343', 'kavin@gmail.com', 'ka');

-- --------------------------------------------------------

--
-- Table structure for table `vehicle`
--

CREATE TABLE IF NOT EXISTS `vehicle` (
  `vtype` text NOT NULL,
  `rows` int(11) NOT NULL,
  `cols` int(11) NOT NULL,
  `cost` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `vehicle`
--

INSERT INTO `vehicle` (`vtype`, `rows`, `cols`, `cost`) VALUES
('Bike', 3, 3, 100),
('Car', 4, 4, 150);

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
