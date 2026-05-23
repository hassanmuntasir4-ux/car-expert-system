% =========================================
% Car Expert System - Corrected Version
% =========================================
:- dynamic known/2.

% ---------- Start ---------
start :-
    retractall(known(_, _)),
    writeln('Car Expert System'),
    nl,
    diagnose.

% ---------- Diagnosis ---------
diagnose :-
    fault_system(System),
    fault_part(Part),
    part(System, Part),
    nl,
    write('System: '), write(System), nl,
    write('Part: '), write(Part), nl,
    repair_advice(Part, Advice),
    write('Advice: '), write(Advice), nl, !.
diagnose :-
    write('No diagnosis found.'), nl.

% ---------- Parts ---------
part(engine, spark_plugs).
part(engine, fuel_pump).
part(electrical, battery).
part(electrical, alternator).
part(cooling, radiator).
part(cooling, thermostat).
part(braking, brake_pads).
part(braking, brake_discs).

% ---------- Symptoms ---------
symptom(hard_start).
symptom(dim_lights).
symptom(engine_misfire).
symptom(engine_overheating).
symptom(brake_noise).
symptom(coolant_leak).

% ---------- Rules ---------
fault_system(electrical) :-
    yes(hard_start),
    yes(dim_lights).
fault_system(engine) :-
    yes(engine_misfire).
fault_system(cooling) :-
    yes(engine_overheating).
fault_system(braking) :-
    yes(brake_noise).

fault_part(battery) :-
    fault_system(electrical),
    yes(dim_lights).
fault_part(alternator) :-
    fault_system(electrical),
    yes(hard_start).
fault_part(spark_plugs) :-
    fault_system(engine),
    yes(engine_misfire).
fault_part(radiator) :-
    fault_system(cooling),
    yes(coolant_leak).
fault_part(brake_pads) :-
    fault_system(braking),
    yes(brake_noise).

% ---------- Advice ---------
repair_advice(battery, 'Replace battery').
repair_advice(alternator, 'Check alternator').
repair_advice(spark_plugs, 'Replace spark plugs').
repair_advice(radiator, 'Check radiator').
repair_advice(brake_pads, 'Replace brake pads').

% ---------- Ask ---------
yes(S) :-
    known(S, yes), !.
yes(S) :-
    known(S, no), !, fail.
yes(S) :-
    ask(S).

ask(S) :-
    write('Does the car have '), write(S), write('? '),
    read(A),
    asserta(known(S, A)),
    A = yes.