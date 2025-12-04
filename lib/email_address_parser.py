#!/usr/bin/env python3
# lib/email_address_parser.py

import re


class EmailAddressParser:
    """Parse email addresses from a string separated by commas and/or spaces"""
    
    def __init__(self, email_addresses):
        """
        Initialize with a string of email addresses
        
        Args:
            email_addresses (str): String containing email addresses
                                   separated by commas and/or spaces
        """
        self.email_addresses = email_addresses
    
    def parse(self):
        """
        Parse the email addresses string into a list of unique, sorted emails
        
        Returns:
            list: Sorted list of unique email addresses
        """
        # Use regex to split by comma and/or space
        # Pattern: split on comma, space, or combination of both
        # r'[,\s]+' matches one or more commas or whitespace characters
        emails = re.split(r'[,\s]+', self.email_addresses)
        
        # Filter out empty strings and non-email strings
        # Email pattern: must contain @ symbol with text before and after
        # Simple pattern: \S+@\S+ (non-whitespace chars, @, non-whitespace chars)
        valid_emails = [email for email in emails if email and '@' in email]
        
        # Convert to set to get unique values, then back to sorted list
        unique_emails = sorted(set(valid_emails))
        
        return unique_emails