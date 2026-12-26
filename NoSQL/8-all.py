#!/usr/bin/env python3
"""
Module containing a function to list all documents in a MongoDB collection.
"""


def list_all(mongo_collection):
    """
    List all documents in a MongoDB collection.

    Args:
        mongo_collection: The pymongo collection object.

    Returns:
        list: A list of all documents, or an empty list if none exist.
    """
    if mongo_collection is None:
        return []
    return list(mongo_collection.find())
