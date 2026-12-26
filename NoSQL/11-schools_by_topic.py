#!/usr/bin/env python3
"""
Module containing a function to find schools by a specific topic.
"""


def schools_by_topic(mongo_collection, topic):
    """
    Return the list of schools having a specific topic.

    Args:
        mongo_collection: The pymongo collection object.
        topic (str): The topic searched.

    Returns:
        list: A list of matching school documents.
    """
    return list(mongo_collection.find({"topics": topic}))
