import random
import itertools
path = "roygbv" * 1000000
directions = "yygoyovgyovyorrrorvovyvrogvrroorrvvvoorgrorrrgyrryovyyovrygrooyvoroovyroyoovyvoovvrroyvrvyggrroyvyorvoyrvgrrvvrorroryrvorvovyyrgyorryovyvvryggyovvyvovvrvovovrgvrvgovoyrrrrrvovrgvyyogogorvvgrrvoyoyrvryyvyrroyvgvrvvvvrororrrryyrvvovyooooroygvrvrorvrvrvoogrryggovogvygrvvrgvoorvgyyyrgryvvovrgvoorrvgrgyvyvvovoroororvgorrgvgyorgovvovrovorvroovrgvyovorogvovrrovorvyoooorogoygvvvvvgvyrogovgyovgrrrgyvrrgovrrorogrrorvyrvoyovorvygroyrorrgyyyrogryvyvvrovgvorvggvoovgroooyrrvyggygoryroyvorrvyovorrovyvovogyvrrvyoorgovoyggygvgrrgrvrrorvrggyvovoyvyyryoyoovyryrvyorgrrrvvrvrvvoyyvrvvgoyvvoovrvvvvgvyvyovgvrooyoogvgoogvyoorvrvrgvrvorogovvvrogvvoyggvygroooyrrrgyrrooryoovrvoyggrygyoorgyyrvrrrvvogoroyovorgryrroorrooogvrogyyryrorrgrrvogoyooroogyroorvryrggoovorrvygvvrgogooryrvvrvrgggyovrggyooovrgoggrvoyooggrvoorvygyrryvrgoryooorvgrgogovgrvyyooogrorgoyoyyyryryvvyyvrrrogvygrrrvvrgvoorgrrrygvvroroovovryrgoryrgrrvoyvgvgvorovorvvyvgrryrrryoyvyoorrorogyovyovrrrgryvrrrroorvogvvvyvggovyyvro"

def partOne():
    currentIndex = 0
    totalDistance = 0
    i = 0
    for i, point in enumerate(directions):
        if i == 0:
            nextIndex = path.find(point)
        else:
            nextIndex = path.find(point, currentIndex + 1)
        print(nextIndex)
        if nextIndex != -1:
            distance = nextIndex - currentIndex
            totalDistance = totalDistance + distance
            currentIndex = nextIndex
        else:
            break
    print(totalDistance)

from collections import Counter


def partTwo(directions):
    track = "roygbv"
    pos = {char: idx for idx, char in enumerate(track)}
    
    # Count how many times each color appears in your input
    counts = Counter(directions.strip())
    max_distance = 0

    # Permute the order in which you execute the 6 color groups
    for color_order in itertools.permutations(track):
        # Build the rearranged instruction string (e.g., "rrrrvvvvbbbb...")
        rearranged_directions = "".join(color * counts[color] for color in color_order)
        
        # Run the exact same distance calculation from Part 1
        currentIndex = 0  # Starts on 'r' (index 0 of "roygbv")
        totalDistance = 0
        
        for point in rearranged_directions:
            targetIndex = pos[point]
            distance = (targetIndex - currentIndex - 1) % 6 + 1
            totalDistance += distance
            currentIndex = targetIndex
            
        if totalDistance > max_distance:
            max_distance = totalDistance

    print(max_distance)


partTwo(directions)