
import datetime
from chronostruct import ChronoStruct, TemporalNode

cs = ChronoStruct()

# Add nodes
cs.add_node(TemporalNode("A", datetime.datetime(2023, 1, 1), {"info": "Start"}))
cs.add_node(TemporalNode("B", datetime.datetime(2023, 6, 1), {"info": "Mid"}))
cs.add_node(TemporalNode("C", datetime.datetime(2024, 1, 1), {"info": "End"}))

# Add edges
cs.add_edge("A", "B", "progresses_to")
cs.add_edge("B", "C", "evolves_to")

# Visualize all
cs.visualize(title="Full Timeline")

# Filter and visualize
sub = cs.filter_by_time_range(datetime.datetime(2023, 5, 1), datetime.datetime(2023, 12, 1))
cs.visualize(graph=sub, title="Filtered Timeline")
