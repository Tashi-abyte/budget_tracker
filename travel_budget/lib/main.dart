// lib/main.dart
import 'package:flutter/material.dart';
import 'package:http/http.dart' as http;
import 'dart:convert';

void main() => runApp(const MaterialApp(home: TripList()));

class TripList extends StatefulWidget {
  const TripList({super.key});
  @override
  State<TripList> createState() => _TripListState();
}

class _TripListState extends State<TripList> {
  Future<List> fetchTrips() async {
    final response = await http.get(Uri.parse('http://10.0.2.2:8000/trips/'));
    return json.decode(response.body);
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text("My Trips")),
      body: FutureBuilder<List>(
        future: fetchTrips(),
        builder: (context, snapshot) {
          if (snapshot.connectionState == ConnectionState.waiting)
            return const CircularProgressIndicator();
          if (!snapshot.hasData) return const Text("No trips found.");
          return ListView.builder(
            itemCount: snapshot.data!.length,
            itemBuilder: (context, index) =>
                ListTile(title: Text(snapshot.data![index]['destination'])),
          );
        },
      ),
    );
  }
}
