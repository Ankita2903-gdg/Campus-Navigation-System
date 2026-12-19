
# =====================================================
# CAMPUS NAVIGATION WITH DYNAMIC ROAD RESTRICTIONS
# =====================================================


# PART 1: CREATING LOCATIONS AND GRAPH

locations = [
    "Main Gate",
    "CSE",
    "Library",
    "Canteen",
    "Auditorium"
]

graph = {}

for location in locations:
    graph[location] = []


# PART 2: ADDING ROADS

def add_road(start, end, distance, time, accessible):

    road1 = {
        "to": end,
        "distance": distance,
        "time": time,
        "accessible": accessible,
        "blocked": False
    }

    road2 = {
        "to": start,
        "distance": distance,
        "time": time,
        "accessible": accessible,
        "blocked": False
    }

    graph[start].append(road1)
    graph[end].append(road2)


add_road("Main Gate", "CSE", 120, 2, True)
add_road("Main Gate", "Library", 180, 3, True)
add_road("CSE", "Library", 70, 1, False)
add_road("CSE", "Canteen", 100, 2, True)
add_road("Library", "Auditorium", 80, 2, True)
add_road("Canteen", "Auditorium", 50, 1, True)


# PART 3: CHECKING ROAD CONDITIONS

def valid_road(road, wheelchair):

    if road["blocked"] == True:
        return False

    if wheelchair == True and road["accessible"] == False:
        return False

    return True


# PART 4: DIJKSTRA'S ALGORITHM

def dijkstra(start, destination, wheelchair):

    distance = {}
    previous = {}
    unvisited = []

    for location in locations:

        distance[location] = float("inf")
        previous[location] = None
        unvisited.append(location)

    distance[start] = 0

    while len(unvisited) > 0:

        current = None
        minimum_distance = float("inf")

        # Find the unvisited location with minimum distance

        for location in unvisited:

            if distance[location] < minimum_distance:

                minimum_distance = distance[location]
                current = location

        if current == None:
            break

        unvisited.remove(current)

        if current == destination:
            break

        # Visit connected roads

        for road in graph[current]:

            if valid_road(road, wheelchair) == False:
                continue

            neighbour = road["to"]

            if neighbour in unvisited:

                new_distance = distance[current] + road["distance"]

                if new_distance < distance[neighbour]:

                    distance[neighbour] = new_distance
                    previous[neighbour] = current

    if distance[destination] == float("inf"):
        return None

    # Reconstruct the shortest path

    path = []
    current = destination

    while current != None:

        path.append(current)
        current = previous[current]

    path.reverse()

    return path


# PART 5: BREADTH FIRST SEARCH (BFS)

def bfs(start, destination, wheelchair):

    queue = []
    visited = []

    queue.append([start])
    visited.append(start)

    while len(queue) > 0:

        path = queue.pop(0)
        current = path[-1]

        if current == destination:
            return path

        for road in graph[current]:

            if valid_road(road, wheelchair) == False:
                continue

            neighbour = road["to"]

            if neighbour not in visited:

                visited.append(neighbour)

                new_path = path + [neighbour]
                queue.append(new_path)

    return None


# PART 6: MANDATORY INTERMEDIATE LOCATIONS

def complete_route(start, destination, stops, wheelchair, method):

    points = [start]

    for stop in stops:
        points.append(stop)

    points.append(destination)

    final_path = [start]

    for i in range(len(points) - 1):

        if method == "shortest":

            part = dijkstra(
                points[i], points[i + 1], wheelchair
            )

        else:

            part = bfs(
                points[i], points[i + 1], wheelchair
            )

        if part == None:
            return None

        for j in range(1, len(part)):
            final_path.append(part[j])

    return final_path


# PART 7: CALCULATING ROUTE DETAILS

def route_details(path):

    total_distance = 0
    total_time = 0

    for i in range(len(path) - 1):

        start = path[i]
        end = path[i + 1]

        for road in graph[start]:

            if road["to"] == end:

                total_distance = total_distance + road["distance"]
                total_time = total_time + road["time"]

                break

    intermediate = len(path) - 2

    # Store results in a dictionary

    details = {
        "distance": total_distance,
        "time": total_time,
        "intermediate": intermediate
    }

    return details


# PART 8: BLOCKING A ROAD

def block_road(start, end):

    found = False

    for road in graph[start]:

        if road["to"] == end:

            road["blocked"] = True
            found = True

    for road in graph[end]:

        if road["to"] == start:
            road["blocked"] = True

    return found


# DISPLAYING ROUTE

def display_route(path, heading):

    print("\n", heading)

    if path == None:

        print("No valid route exists.")
        return

    print("Selected Route:")
    print(" -> ".join(path))

    details = route_details(path)

    print("Total Distance:", details["distance"], "metres")

    print("Estimated Time:", details["time"], "minutes")

    print("Intermediate Locations:", details["intermediate"])


# PART 9: MAIN PROGRAM

print("\n===================================")
print("       CAMPUS NAVIGATION SYSTEM")
print("===================================")

print("\nAvailable Locations:")

for location in locations:
    print(location)


# USER INPUT

start = input("\nEnter starting location: ").strip()
destination = input("Enter destination: ").strip()


# VALIDATING START AND DESTINATION

valid_start = False
valid_destination = False

for location in locations:

    if start.lower() == location.lower():

        start = location
        valid_start = True

    if destination.lower() == location.lower():

        destination = location
        valid_destination = True


if valid_start == False or valid_destination == False:

    print("Invalid location entered.")

elif start == destination:

    print("Starting location and destination are same.")

else:

    # WHEELCHAIR ACCESSIBILITY

    choice = input(
        "\nNeed wheelchair accessible route? (yes/no): "
    ).strip().lower()

    wheelchair = False

    if choice == "yes":
        wheelchair = True


    # MANDATORY STOPS

    stop_input = input(
        "\nEnter mandatory stops separated by commas "
        "or press Enter for none: "
    ).strip()

    stops = []
    invalid_stop = False

    if stop_input != "":

        entered_stops = stop_input.split(",")

        for stop in entered_stops:

            stop = stop.strip()
            valid_stop = False

            for location in locations:

                if stop.lower() == location.lower():

                    stops.append(location)
                    valid_stop = True
                    break

            if valid_stop == False:

                print("Invalid mandatory location:", stop)
                invalid_stop = True


    # CHECKING MANDATORY LOCATIONS

    invalid_stops = False

    for stop in stops:

        if stop == start or stop == destination:
            invalid_stops = True

    if invalid_stop == True or invalid_stops == True:

        print("Please enter valid mandatory locations.")

    else:

        # SHORTEST ROUTE

        shortest = complete_route(
            start, destination, stops,
            wheelchair, "shortest"
        )

        display_route(shortest, "SHORTEST DISTANCE ROUTE")


        # ALTERNATIVE ROUTE

        alternative = complete_route(
            start, destination, stops,
            wheelchair, "alternative"
        )

        display_route(
            alternative,
            "ALTERNATIVE ROUTE (MINIMUM ROADS)"
        )


        # ROAD BLOCKAGE

        block_choice = input(
            "\nDo you want to block a road? (yes/no): "
        ).strip().lower()

        if block_choice == "yes":

            road_start = input("Enter first location: ").strip()
            road_end = input("Enter second location: ").strip()

            valid_first = False
            valid_second = False

            for location in locations:

                if road_start.lower() == location.lower():

                    road_start = location
                    valid_first = True

                if road_end.lower() == location.lower():

                    road_end = location
                    valid_second = True

            if valid_first == False or valid_second == False:

                print("Invalid location.")

            elif road_start == road_end:

                print("A road must connect two different locations.")

            else:

                result = block_road(road_start, road_end)

                if result == True:

                    print("\nRoad blocked successfully!")

                    updated = complete_route(
                        start, destination, stops,
                        wheelchair, "shortest"
                    )

                    display_route(
                        updated,
                        "UPDATED ROUTE AFTER ROAD BLOCKAGE"
                    )

                else:

                    print("No direct road exists between these locations.")

        print("\nThank you for using Campus Navigation System!")
