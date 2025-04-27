"""

Hückel Molecular Orbital Theory Algorithm

To reiterate, I would like to address the following goals within my algorithm for solving HMO energy approximations for conjugated systems:
1. Build and solve the Hückel matrix for any conjugated system with n atoms
    Subgoal: allow for user input of unique adjacency matrices (i.e. unique Hückel matrices).
2. Output the sorted molecular orbital energies
    a. Fill the molecular orbitals with the number of π-electrons according to the Pauli Exclusion Principle and Aufbau Principle (important rules that describe the quantum mechanical behavior of electrons).
3. Compare the energy of the system to the sum of ethene’s π-MO energies (as a reference).
4. Analyze how conjugation affects molecular stability—does it increase linearly, exponentially, or neither?
    a. Subgoal: analyze another effect of conjugation by visualizing the change in the gap between the highest occupied MO (HOMO) and lowest unoccupied MO (LUMO).
"""
import numpy as np
import matplotlib as plt
import math

def adjacency_matrix():
    """
    inputs: user-defined (within the terminal) number of atoms = n, the dimension of the matrix. The user then inputs
    the adjacency matrix where alpha (i = j) = 0, and beta (atoms are connected, so i+1 = j or i = 1, j = n and i = n, j = 1) = 1
    function: creates the adjacency matrix which encodes the connectivity of the molecule
    :return: numpy array of the adjacency matrix
    """
    # Various prompts explaining how the user should input the rows of the adjacency matrix.
    n = int(input("Enter the number of carbon atoms: "))
    print("Enter the adjacency matrix row by row, separating entries with spaces (entries should be 0 or 1): ")
    print("An example for a 4-atom conjugated molecule (1,3-butadiene) first row (carbons 1 and 2 are bonded) : 0 1 0 0")

    rows = [] # intializes a blank list that can be appended later with the row inputs from the user.
    for i in range(n):
        while True:
            user_input = input(f"Row {i+1}: ").strip()
            entries = user_input.split()
            if len(entries) != n:
                print(f"The row must have exactly {n} entries. Try again.") # ensures that the row has n entries.
                continue
            try:
                row = [int(x) for x in entries] # setting up a conditional to test non 0 or 1 integer values input by the user.
                if any(x not in (0,1) for x in row):
                    print(f" Only 0s and 1s are permitted; you entered {row}. Try again.")
                    continue
                rows.append(row)
                break
            except ValueError:
                print("Invalid input. Only integers 0 and 1 are allowed.")

    adjacency_matrix = np.array(rows)
    return adjacency_matrix


def huckel_matrix(adjacency_matrix, alpha = 0, beta = -1):
    """
    :param adjacency_matrix: predetermined numpy array from the adjacency_matrix() function, which is a translation of
    the molecule into code. Alpha and beta being predetermined allows for simpler calculations and easier comparison of
    molecules rather than using their actual experimental values (which would be floating point numbers).
    :param alpha: Coulomb integral -- relative energy determination (of an isolated p-orbital)
    :param beta: Resonance integral -- interaction of p-orbitals has a stabilization factor (-1) when two p-orbitals interact.
    :return: numpy array of the Hückel Matrix
    """
    n = len(adjacency_matrix) # sets up an index with which we can create a Huckel matrix that is the same size as the
    # adjacency matrix.
    huckel_matrix = np.zeros((n, n)) # create a matrix of 0 that is n x n (same dimension as the adjacency matrix).
    for i in range(n):
        for j in range(n):
            if i == j:
                huckel_matrix[i][j] = alpha # this fills the diagonals of the Huckel matrix with alpha (0)
            elif adjacency_matrix[i][j] == 1:
                huckel_matrix[i][j] = beta # this fills each entry where resonance would occur (adjacent atoms) with beta (-1).
    print(f"The Huckel Matrix for the molecule is: \n {huckel_matrix}") # prints the Huckel matrix for the user to visualize.
    return huckel_matrix

def solve_huckel(huckel_matrix):
    """
    :param huckel_matrix: Hückel matrix (numpy array) generated from the huckel_matrix() function.
    function: using np.linalg.eigh(), the eigenvalues and corresponding eigenvectors of huckel_matrix will be found.
    Since MOs exist in atoms range from low to high energy, the eigenvalues and eigenvectors output from the np.linalg.eigh()
    do not need to be sorted since this function sorts outputs in ascending order.
    :return: a tuple of eigenvalues and eigenvectors (the eigenvalues represent the MO energies, and the eigenvectors
    represent the MOs themselves).
    """
    return (energies, orbitals)

def total_pi_energy(energies, num_Pi_electrons):
    """
    :param energies: numpy array of MO energies (eigenvalues)
    :param num_Pi_electrons: an integer float of the molecule's number of pi electrons.
    function: using ideas from quantum mechanics (the Pauli Exclusion and Aufbau Principles), the total energy of the pi
    conjugated system will be calculated (i.e. only two electrons per MO, filling lowest orbital to highest orbital).
    :return: A floating-point value sum of the total π-molecular orbital energy (E_total)
    """
    return E_total

def rel_stability(E_total, n_ethene):
    """
    :param E_total:total π-MO energy of the conjugated system of the molecule, a floating point number.
    :param n_ethene: number of ethene molecules that each have a defined pi-MO energy of 2α, where α = 0.
    function: calculate the difference between the total approximated π-MO energy for the molecule of choice and n ethene
    molecules (the simplest conjugated molecule with two carbon atoms); this is supposed to represent the stabilization
    of conjugation.
    :return: a floating-point value representing the change in energy between E_total and n_ethene molecules.
    """
    return E_stabilization

if __name__ == "__main__":
   """
   Main function where we can test out the algorithm and plot the increase in stabilization as the number of C atoms in
   the conjugated system increases.
   """
   adj = adjacency_matrix()
   huckel = huckel_matrix(adj)



