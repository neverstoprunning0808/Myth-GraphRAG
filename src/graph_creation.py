import re
import json


import_nodes_query = """
MERGE (b:Book {id: $book_id})
MERGE (b)-[:HAS_CHUNK]->(c:__Chunk__ {id: $chunk_id})
SET c.text = $text
WITH c
UNWIND $data AS row
MERGE (n:__Entity__ {name: row.entity_name})
SET n:$(row.entity_type),
    n.description = coalesce(n.description, []) + [row.entity_description]
MERGE (n)<-[:MENTIONS]-(c)
"""

import_relationships_query = """
UNWIND $data AS row
MERGE (s:__Entity__ {name: row.source_entity})
MERGE (t:__Entity__ {name: row.target_entity})
CREATE (s)-[r:RELATIONSHIP {description: row.relationship_description, strength: row.relationship_strength}]->(t)
"""



SUMMARIZE_PROMPT = """
You are a helpful assistant responsible for generating a comprehensive summary of the data provided below.
Given one or two entities, and a list of descriptions, all related to the same entity or group of entities.
Please concatenate all of these into a single, comprehensive description. Make sure to include information collected from all the descriptions.
If the provided descriptions are contradictory, please resolve the contradictions and provide a single, coherent summary.
Make sure it is written in third person, and include the entity names so we have the full context.

#######
-Data-
Entities: {entity_name}
Description List: {description_list}
#######
Output:
"""


REL_SUMMARIZE_PROMPT = """
You are summarizing the relationship between two entities.

Given multiple descriptions of interactions between the same pair of entities:

- Identify the dominant recurring relationship.
- Prioritize information appearing across multiple descriptions.
- Focus on long-term relationship characteristics rather than isolated events.
- Mention important events only when they support the relationship.
- Write a concise summary in third person.

Source: {source}
Target: {target}

Descriptions:
{description_list}

Output:
"""


def get_summarize_prompt(entity_name, description_list):
    return SUMMARIZE_PROMPT.format(
        entity_name=entity_name,
        description_list=description_list)

def get_summarize_prompt_rels(source, target, description_list):
    return REL_SUMMARIZE_PROMPT.format(
        source=source,
        target=target,
        description_list=description_list)

