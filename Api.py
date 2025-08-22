from flask import Flask , request, jsonify

Fruits = [
    {
        'name' : 'Apple',
        'colour' : 'Red',
        'Value' : 50
    },
    {
        'name' : 'Mango',
        'colour' : 'Yellow',
        'Value' : 70
    },
    {
        'name' : 'Grapes',
        'colour' : 'Green',
        'Value' : 40
    },
    {
        'name' : 'Berry',
        'colour' : 'Blue',
        'Value' : 60
    }
]


Api = Flask(__name__)

@Api.route("/all",methods=["GET"])
def Get_Allfruit() :
    return jsonify(Fruits)

@Api.route("/add", methods=["POST"])
def add_fruit():
    data = request.get_json()
    Fruits.append(data)
    return jsonify({"message": "Added successfully"}), 201

@Api.route("/update/<name>", methods=["PUT"])
def update_fruit(name):
    data = request.get_json()
    for fruit in Fruits:
        if fruit['name'].lower() == name.lower():
            fruit['name'] = data.get('name', fruit['name'])
            fruit['colour'] = data.get('colour', fruit['colour'])
            fruit['Value'] = data.get('Value', fruit['Value'])
    return jsonify({"message": "Added successfully"}), 201

@Api.route("/get/<name>", methods=["GET"])
def get_one_fruit(name):
    for fruit in Fruits:
        if fruit['name'].lower() == name.lower():
            return jsonify(fruit)
    return jsonify({"error": "Fruit not found"}), 404

@Api.route('/delete/<name>', methods=['DELETE'])
def delete_fruit(name):
    for index, fruit in enumerate(Fruits):
        if fruit['name'].lower() == name.lower():
            deleted = Fruits.pop(index)
            return jsonify({'message': 'Fruit deleted', 'fruit': deleted}), 200
    return jsonify({'error': 'Fruit not found'}), 404

if __name__  ==  "__main__":
    Api.run(debug=True)