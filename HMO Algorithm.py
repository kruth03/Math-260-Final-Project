"""

Hückel Molecular Orbital Theory Algorithm

To reiterate, I would like to address the following goals within my algorithm for solving HMO energy approximations for conjugated systems:
1. Build and solve the Hückel matrix for any conjugated system with n atoms
    Subgoal: allow for user input of unique adjacency matrices (i.e. unique Hückel matrices).
2. Output the total molecular orbital energy of the molecule
    a. Fill the molecular orbitals with the number of π-electrons according to the Pauli Exclusion Principle and Aufbau Principle (important rules that describe the quantum mechanical behavior of electrons).
3. Compare the energy of the system to the sum of ethene’s π-MO energies (as a reference).
4. Analyze how conjugation affects molecular stability—does it increase linearly, exponentially, or neither?
    a. Subgoal: analyze another effect of conjugation by visualizing the change in the gap between the highest occupied MO (HOMO) and lowest unoccupied MO (LUMO).
"""
import numpy as np
import matplotlib.pyplot as plt

def adjacency_matrix(n):
    """
    inputs: user-defined (within the terminal) number of atoms = n, the dimension of the matrix. The user then inputs
    the adjacency matrix where alpha (i = j) = 0, and beta (atoms are connected, so i+1 = j or i = 1, j = n and i = n, j = 1) = 1
    function: creates the adjacency matrix which encodes the connectivity of the molecule
    :return: numpy array of the adjacency matrix
    """
    # Various prompts explaining how the user should input the rows of the adjacency matrix.
    print("Enter the adjacency matrix row by row, separating entries with spaces (entries should be 0 or 1): ")
    print("An example for a 4-atom conjugated molecule (1,3-butadiene) first row (carbons 1 and 2 are bonded) : 0 1 0 0")

    matrix = [] # intializes a blank list that can be appended later with the row inputs from the user.
    for i in range(n):
        while True:
            try:
                row = list(map(int, input(f"Row {i+1}: ").split()))
                if len(row) != n:
                    print(f"The row must have exactly {n} entries. Try again.") # ensures that the row has n entries.
                    continue
                if any(x not in (0,1) for x in row):
                    print(f" Only 0s and 1s are permitted; you entered {row}. Try again.")
                    continue
                matrix.append(row) # append rows to the matrix list, to be turned into a numpy array in the return statement.
                break

            except ValueError:
                print("Invalid input. Only integers 0 and 1 are allowed.")

    adjacency_matrix = np.array(matrix)
    return adjacency_matrix

def generate_adjacency_matrix_linear(n):
    """
    NEW FUNCTION (not within code plan):
    For linear conjugated molecules (atoms are connected in a "string") an algorithm can be made to generate the
    adjacency matrix so that the user does not have to do it by hand. This can be tedious for molecules with n > 6 carbon
    atoms.
    :param n: integer input number of carbon atoms within the molecule.
    :return: an n x n numpy adjacency matrix representing the connectivity of the molecule in matrix form.
    """
    linear_adj_matrix = np.zeros((n,n), dtype = int)
    for i in range(n-1):
        linear_adj_matrix[i, i+1] = 1 # ensures that the i, i+1 entry is 1 (these atoms are connected)
        linear_adj_matrix[i+1, i] = 1 # ensures that the i+1, i entry is 1 (since these atoms are connected)
    return linear_adj_matrix

def generate_adjacency_matrix_cyclic(n):
    """
    NEW FUNCTION (not within code plan):
    For cyclic conjugated molecules (atoms are connected in a "ring") an algorithm can be made to generate the
    adjacency matrix so that the user does not have to do it by hand. This can be tedious for molecules with n > 6 carbon
    atoms.
    :param n: integer input number of carbon atoms within the molecule.
    :return: an n x n numpy adjacency matrix representing the connectivity of the molecule in matrix form.
    """
    cyclic_adj_matrix = np.zeros((n,n), dtype = int)
    for i in range (n):
        cyclic_adj_matrix[i][(i - 1) % n] = 1 # connects the current atom to the previous atom
        cyclic_adj_matrix[i][(i + 1) % n] = 1 # connects the current atom to the previous atom
    return cyclic_adj_matrix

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
    energies = np.linalg.eigh(huckel_matrix) # the numpy linalg.eigh function solves for the eigenvalues and
    # eigenvectors of the input matrix. In this case, the eigenvalues are the energies of the molecular orbitals, which
    # are the eigenvectors.
    return energies

def total_pi_energy(energies, num_Pi_electrons):
    """
    :param energies: numpy array of MO energies (eigenvalues)
    :param num_Pi_electrons: an integer float of the molecule's number of pi electrons.
    function: using ideas from quantum mechanics (the Pauli Exclusion and Aufbau Principles), the total energy of the pi
    conjugated system will be calculated (i.e. only two electrons per MO, filling lowest orbital to highest orbital).
    :return: A floating-point value sum of the total π-molecular orbital energy (E_total)
    """
    """
       :param energies: numpy array of MO energies (eigenvalues)
       :param num_Pi_electrons: an integer float of the molecule's number of pi electrons.
       function: using ideas from quantum mechanics (the Pauli Exclusion and Aufbau Principles), the total energy of the pi
       conjugated system will be calculated (i.e. only two electrons per MO, filling lowest orbital to highest orbital).
       :return: A floating-point value sum of the total π-molecular orbital energy (E_total)
       """
    # In symmetric molecules, sometimes molecular orbitals can be degenerate or have the same energy. In this case, the
    # orbitals fill according to Hund's rule, which means putting one electron in each degenerate MO and then pairing.

    n = len(energies)
    tol = 1e-16  # tolerance (machine epsilon) difference between energies that classifies orbitals as degenerate.
    E_total = 0
    i = 0

    while num_Pi_electrons > 0 and i < n:
        # find degenerate orbitals (orbitals with the same energy/eigenvalue)
        deg_index = [i]
        for j in range(i + 1, n):
            if abs(energies[j] - energies[i]) < tol:
                deg_index.append(j)
            else:
                break
        num_deg = len(deg_index)
        if num_Pi_electrons >= 2 * num_deg:
            # Fill all degenerate orbitals
            E_total += 2 * np.sum(energies[deg_index])
            num_Pi_electrons -= 2 * num_deg  # recalculate the number of remaining pi electrons after filling.
        elif num_Pi_electrons >= num_deg:
            # fill degenerate orbital with 1 electron (in accordance with Hund's rule).
            E_total += np.sum(energies[deg_index])
            num_Pi_electrons -= num_deg  # recalculate the number of pi electrons remaining after filling (with only 1 e-).
        else:
            E_total += np.sum(energies[deg_index[:num_Pi_electrons]])
            num_Pi_electrons = 0
        i += num_deg

    print(f"the total π-molecular orbital energy for the molecule is {E_total}")

    return E_total
def rel_stability(E_total, n):
    """
    :param E_total:total π-MO energy of the conjugated system of the molecule, a floating point number.
    :param n: number of carbon atoms within the  molecule, used to calculate the number of ethene molecules needed for
    the relative stability calculation.
    function: calculate the difference between the total approximated π-MO energy for the molecule of choice and n ethene
    molecules (the simplest conjugated molecule with two carbon atoms); this is supposed to represent the stabilization
    of conjugation.
    :return: a floating-point value representing the change in energy between E_total and n_ethene molecules.
    """
    beta = -1 # physical representation of the resonance integral (which lowers the energy of the system). By convention,
    # lower energy is represented by negative values.
    n_ethene = n * beta # calculates the number of ethene molecules needed to approximate the energy difference caused by
    # conjugation -- ethene has two carbon atoms thus n / 2 yields the number of ethene molecules that approximate the system.
    print(f"the energy of n_ethene molecules = {n_ethene}")
    E_stabilization = E_total - n_ethene
    return E_stabilization

def HMO_calculation(n, num_Pi_electrons, mode = 'linear'):
    """
    Call one function that will perform the entire Huckel Molecular Orbital calculations for a specified linear molecule.
    :param n: number of carbon atoms within the molecule
    :param num_Pi_electrons: number of pi electrons within the molecule (2*number of double bonds).
    :param mode: allows the user to input what kind of molecule is being investigated (linear, cyclic) which dictates
    how the adjacency matrix is created/which helper function is used.
    :return: E_stabilization (energy stabilization for conjugation compared to n_ethene molecules)
    """
    if mode == 'linear':
        adj_mat = generate_adjacency_matrix_linear(n) # if the user inputs 'linear', then the linear adjacency helper
        # function is used to create the adjacency matrix.
    elif mode == 'cyclic':
        adj_mat = generate_adjacency_matrix_cyclic(n) # if the user inputs 'cyclic', then the cyclic adjacency helper
        # function is used to create the adjacency matrix.
    else:
        adj_mat = adjacency_matrix(n) # if no input is given for the mode, then the user can manually input the molecule's
        # adjacency matrix.

    huckel_mat = huckel_matrix(adj_mat, alpha=0, beta=-1) # calculate the huckel matrix using the predefined helper function.
    energies, orbitals = solve_huckel(huckel_mat) # calculate the energies and orbitals via the predefined helper function.
    E_total = total_pi_energy(energies, num_Pi_electrons) # calculate the total pi-molecular energy via the predefined helper function.
    E_stabilization = rel_stability(E_total, n) # calculate the relative stability of the molecule compared to n/2-ethene molecules
    # using the predefined helper function.

    print(f"E_stabilization = {E_stabilization}")
    return E_stabilization

if __name__ == "__main__":
   """
   Main function where we can test out the algorithm and plot the increase in stabilization as the number of C atoms in
   the conjugated system increases, test the functions, and explore the algorithm in general!
   
   1) Let's look at how increasing the number of carbons within a linear molecule increases the relative stability compared to 
   n_ethene molecules.
    - First, the E_stabilization will be calculated for 5 conjugated molecules, with increasing numbers of carbon atoms
    and pi electrons. 
    - Second, the E_stabilization as a function of carbon atoms (n) will be plotted to show how increasing conjugation
    lowers the energy of the molecule. The lower the energy of the molecule compared to n/2 number of ethene molecules, 
    the more negative E_stabilization will be.
    
   2) Now, we can investigate the role of conjugation in stabilizing a cyclic conjugated molecule. 
   - E_stabilization will be calculated for each cyclic molecule, with increasing numbers of carbon atoms and pi electrons.
   - Then, E_stabilization as a function of carbon atoms (n) will be plotted to show how increasing conjugation (generally)
   lowers the energy of the molecule. Keep note of two special cases where n = 6 and n = 7.
   
   3) Testing the algorithm. This code has been commented out, however, to ensure that the algorithm is running
   correctly, a few test cases have been created within the main function. 
   - a) This test case calculates the molecular orbital energy of ethene, the molecule being used within the E_stabilization 
   calculations. The analytical HMO theory solution for ethene is 2𝛽, thus the expected outcome after running the test 
   case should be E_total = -2.0 and E_stabilization = 0.0
   - b) This test case calculates the molecular orbital energy of an incredibly long molecule. It ensures that the code
   is stable when calculating large determinants and adding small values together. 
   - c) This test case calculates the pi-molecular orbital energy of benzene, a well-studied molecule that has well-characterized
   approximate solutions in the literature for its E_total (-8.0) and E_stabilization (-2.0) compared to n_ethene molecules. 
   """
   # assign beta = -1
   beta = -1

   print("\n=== Linear Conjugated Molecules ===\n")
   # 1a) Calculate E_stabilization between LINEAR conjugated molecules with Ethene being the zero-point of energy.
   ethene = HMO_calculation(2,2, 'linear') # n = 2, pi electrons = 2
   butadiene = HMO_calculation(4,4,'linear') # n = 4, pi electrons = 4
   hexatriene = HMO_calculation(6,6, 'linear') # n = 6, pi electrons = 6
   octatetraene = HMO_calculation(8,8, 'linear') # n = 8, pi electrons = 8
   decapentaene = HMO_calculation(10,10, 'linear') # n = 10, pi electrons = 10
   dodecahexaene = HMO_calculation(12,12, 'linear') # n = 12, pi electrons = 12

    # 1b) Plot E_stabilization versus number of carbon atoms (n)
   E_values = np.array([ethene, butadiene, hexatriene, octatetraene, decapentaene, dodecahexaene])
   n_values = np.array([2, 4, 6, 8, 10, 12])
   plt.plot(n_values, E_values, marker='o')
   plt.xlabel('Number of Carbon atoms (n)')
   plt.ylabel('E_stabilization')
   plt.title("Linear Conjugation Stabilization vs the Number of Carbon Atoms")
   plt.grid(True)
   # plt.savefig('Linear conjugation stabilization vs number of carbon atoms.png')
   plt.show()

   print("\n=== Cyclic Conjugated Molecules ===\n")
   # 2a) Calculate E_stabilization between CYCLIC conjugated molecules and n ethene molecules.
   cyclopropenyl_cation = HMO_calculation(3,2, 'cyclic')
   benzene = HMO_calculation(6,6,'cyclic')
   cycloheptatrienyl_cation = HMO_calculation(7, 6, 'cyclic')
   cyclononatetraenyl_anion = HMO_calculation(9, 10, 'cyclic')

  # 2b) Plot E_stabilization vs the number of carbon atoms (n)
   E_values = np.array([cyclopropenyl_cation, benzene, cycloheptatrienyl_cation, cyclononatetraenyl_anion])
   n_values = np.array([3,6,7,9])
   plt.plot(n_values, E_values, marker='o')
   plt.xlabel('Number of Carbon atoms (n)')
   plt.ylabel('E_stabilization')
   plt.title("Cyclic Conjugation Stabilization vs the Number of Carbon Atoms")
   plt.grid(True)
   # plt.savefig('Cyclic conjugation stabilization vs number of carbon atoms')
   plt.show()

   print("\n=== Optional Test Cases ===\n")
   # 3a) Test Case: Ethene ( n = 2, num_Pi_electrons = 2)

   # expected_energy = 0
   # calculated_energy = HMO_calculation(2,2,'linear')
   # if np.isclose(expected_energy, calculated_energy, atol = 1e-15):
   #     print(f"Linear HMO Test passed, the calculated stabilization energy = {calculated_energy} = {expected_energy}")
   # else:
   #     print(f"Test failed, expected {expected_energy} but calculated {calculated_energy}")

   # 3b) Test Case: 16-carbon long conjugated molecule (n = 16, num_Pi_electrons = 16)
   # calculated_energy = HMO_calculation(16,16,'linear')
   # assert isinstance(calculated_energy, (int, float, np.floating)),\
   #         "Test failed: calculated energy is not a number"
   # print(f"Long chain molecule test has passed! Stabilization Energy = {calculated_energy}")

   # 3c) Test Case: Cyclic molecule, benzene (n = 6, num_Pi_electrons = 6)
   # expected_energy = -2
   # calculated_energy = HMO_calculation(6,6,'cyclic')
   # if np.isclose(expected_energy, calculated_energy, atol = 1e-15):
   #     print(f"Cyclic HMO Test passed, the calculated stabilization energy = {calculated_energy} = {expected_energy}")
   # else:
   #     print(f"Test failed, expected {expected_energy} but calculated {calculated_energy}")
   #











