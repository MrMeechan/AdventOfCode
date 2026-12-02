from dataclasses import dataclass


@dataclass
class Map:
    source: int
    destination: int
    range: int

@dataclass
class Seed:
    seed: int
    soil: int
    fertilizer: int
    water: int
    light: int
    temperature: int
    humidity: int
    location: int


def read_file(filename):
    file = open(filename, "r")
    data = file.read().strip()
    file.close()
    return data


def generate_maps(data):
    maps = []
    temp_map = []
    for line in data.split("\n")[3:]:
        if line == "":
            continue
        elif len(line.split()) == 3:
            split_line = line.split()
            record = Map(int(split_line[0]), int(split_line[1]), int(split_line[2]))
            temp_map.append(record)
        elif len(line.split()) != 3:
            temp_map.sort(key=lambda x: x.source)
            maps.append(temp_map)
            temp_map = []
    temp_map.sort(key=lambda x: x.source)
    maps.append(temp_map)
    return maps


def get_seeds(data):
    seeds = []
    seed_line = input_data.split("\n")[0].split()[1:]
    for seed in seed_line:
        seeds.append(Seed(int(seed), 0, 0, 0, 0, 0, 0, 0))
    return seeds


def process_seed(seed, maps):
    new_steps = [seed.seed]
    map_number = -1
    for seed_map in maps:
        found = False
        map_number += 1
        for step in seed_map:
            if new_steps[map_number] >= step.source and new_steps[map_number] <= step.source + (step.range):
                difference = new_steps[map_number] - step.source
                new_steps.append(step.destination + difference)
                found = True
                break
        if not found:
            new_steps.append(new_steps[map_number])
    return Seed(*new_steps)


if __name__ == "__main__":
    input_data = read_file("test.txt")
    seed_data = get_seeds(input_data)
    map_data = generate_maps(input_data)

    complete_seeds = []
    for seed in seed_data:
        complete_seeds.append(process_seed(seed, map_data))
    print(complete_seeds)
