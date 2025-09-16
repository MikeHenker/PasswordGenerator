# Advanced Password Generator

## Overview

This is a desktop password generation application built with Python and Tkinter. The application provides a comprehensive GUI-based tool for generating secure passwords with multiple customization options, including traditional random passwords and passphrase generation. It features batch password generation, password history tracking, security validation, and export capabilities for generated passwords.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture
- **GUI Framework**: Tkinter with ttk for modern styling
- **Interface Design**: Single-window application with tabbed interface supporting multiple generation methods
- **Theme Support**: Light and dark theme options with dynamic switching
- **Responsive Design**: Resizable window with scalable components

### Password Generation Engine
- **Cryptographic Security**: Uses Python's `secrets` module for cryptographically secure random number generation
- **Multiple Generation Methods**: 
  - Traditional character-based passwords with customizable character sets
  - Passphrase generation using word lists for better memorability
  - Pronounceable password generation for easier typing
- **Character Set Management**: Configurable inclusion/exclusion of uppercase, lowercase, numbers, and symbols
- **Security Filters**: Options to exclude similar characters (0O1l) and ambiguous symbols

### Data Management
- **Password History**: In-memory storage of generated passwords with timestamps
- **Export Functionality**: Support for JSON and CSV export formats
- **Word Lists**: Built-in dictionary of common words for passphrase generation (1000+ words for entropy)
- **Configuration Persistence**: Settings saved across application sessions

### Security Features
- **Entropy Calculation**: Real-time password strength assessment based on character space and length
- **Input Validation**: Comprehensive validation of user inputs and generated passwords
- **Secure Generation**: All random operations use cryptographically secure random number generators
- **Character Exclusion**: Smart filtering of potentially confusing or problematic characters

### Application Architecture
- **Single-Class Design**: Monolithic class structure containing all functionality
- **Event-Driven**: Tkinter event handling for user interactions
- **Threading Support**: Background processing capabilities for batch operations
- **Error Handling**: Comprehensive exception handling with user-friendly error messages

## External Dependencies

### Core Libraries
- **tkinter**: Built-in Python GUI framework for the user interface
- **secrets**: Cryptographically secure random number generation
- **string**: Character set definitions and string manipulation
- **hashlib**: Cryptographic hashing functions for password validation
- **json**: Configuration and data export in JSON format
- **csv**: Password export in CSV format for spreadsheet compatibility
- **re**: Regular expression pattern matching for validation
- **threading**: Background task processing
- **datetime**: Timestamp generation for password history
- **os**: File system operations for export functionality
- **math**: Mathematical calculations for entropy assessment
- **random**: Fallback random number generation (note: should prefer secrets for security)

### File System Integration
- **Export Capabilities**: Local file system access for saving generated passwords
- **Configuration Storage**: Local storage of user preferences and settings
