# Math 260 Final Project

**_Kaylee Ruth_**

## Collaborate with your team

- [ ] [Invite team members and collaborators](https://docs.gitlab.com/ee/user/project/members/)
- [ ] [Create a new merge request](https://docs.gitlab.com/ee/user/project/merge_requests/creating_merge_requests.html)
- [ ] [Automatically close issues from merge requests](https://docs.gitlab.com/ee/user/project/issues/managing_issues.html#closing-issues-automatically)
- [ ] [Enable merge request approvals](https://docs.gitlab.com/ee/user/project/merge_requests/approvals/)
- [ ] [Set auto-merge](https://docs.gitlab.com/user/project/merge_requests/auto_merge/)

## Test and Deploy

Use the built-in continuous integration in GitLab.

- [ ] [Get started with GitLab CI/CD](https://docs.gitlab.com/ee/ci/quick_start/)
- [ ] [Analyze your code for known vulnerabilities with Static Application Security Testing (SAST)](https://docs.gitlab.com/ee/user/application_security/sast/)
- [ ] [Deploy to Kubernetes, Amazon EC2, or Amazon ECS using Auto Deploy](https://docs.gitlab.com/ee/topics/autodevops/requirements.html)
- [ ] [Use pull-based deployments for improved Kubernetes management](https://docs.gitlab.com/ee/user/clusters/agent/)
- [ ] [Set up protected environments](https://docs.gitlab.com/ee/ci/environments/protected_environments.html)

***





## Using Python to Perform Hückel Molecular Orbital Calculations


## Description
This project is designed to calculate the relative energies of the molecular orbitals of a linear or cyclic conjugated carbon compound. Conjugation plays a role in stabilizing molecules, and is an important concept that many introductory chemistry students are introduced to. However, it is incredibly hard to fully grasp what stability actually means, or to what degree conjugation reduces the energy of a molecule: so the goal of this algorithm is to demonstrate and visualize the stabilizing-effect of lengthening the chain of conjugation within various carbon-containing molecules. 

## Background
_**What is Hückel Molecular Orbital Theory?**_
![localized-and-delocalized-electrons-in-dienes.png](Images%20and%20Equations/localized-and-delocalized-electrons-in-dienes.png)

(_Image from: Chemistry Steps_)

Hückel Molecular Orbital (HMO) theory is a simplified quantum mechanical method used to approximate the energy levels of π (pi) molecular orbitals in conjugated systems. These systems consist of alternating double and single bonds, with overlapping p-orbitals orthogonal to the molecular plane. The π electrons in these systems are delocalized, meaning they are shared across multiple atoms rather than localized between specific pairs.

In HMO theory, this delocalized π system can be modeled as a quantum "box" in which electrons reside. The larger the box (i.e., the more conjugated atoms), the more spatial freedom the electrons have, which reduces electron-electron repulsion and lowers the molecule’s overall energy.

At the heart of quantum chemistry is **the time-independent Schrödinger equation**: 
![Schrodinger eq.png](Images%20and%20Equations/Schrodinger%20eq.png)

Here 
Ψ(𝑥) is the wavefunction or mathematical representation of the electron and 
![H_hat.png](Images%20and%20Equations/H_hat.png) represents the Hamiltonian operator, typically written as:
![hamiltonian.png](Images%20and%20Equations/hamiltonian.png)

Solving this equation yields quantized (or discrete) energy levels. Analytical solutions to the Schrödinger equation can be found for single-electron systems. However, for systems with more than one electron (like conjugated molecules), solving this exactly becomes intractable. Instead, we must find a way to approximate the solution.  

One common approximation method is the linear variational principle, which assumes a trial wavefunction that is a linear combination of basis functions: 
![variational_principe_sum.png](Images%20and%20Equations/variational_principe_sum.png)

A nice result arises that ![E_trial.png](Images%20and%20Equations/E_trial.png)=

![E_trial_value.png](Images%20and%20Equations/E_trial_value.png)

Substituting ![psi_trial.png](Images%20and%20Equations/psi_trial.png)
into the definition of ![E_trial.png](Images%20and%20Equations/E_trial.png) and minimizing ![E_trial.png](Images%20and%20Equations/E_trial.png) by setting dE = 0 yields a system of linear equations:  
![variational_principle_systemsofeq.png](Images%20and%20Equations/variational_principle_systemsofeq.png) 

or H**c** = ES**c**

The above is a generalized eigenvalue problem, which can be solved relatively simply using the idea that 
det(H-ES) = 0 or: 
![eigenvalueproblem_solution.png](Images%20and%20Equations/eigenvalueproblem_solution.png)

Solving this determinant yields a characteristic polynomial whose roots are the approximate energy levels of the system.  

In HMO theory, several key assumptions are made to simplify the determinant even further:  
1. Basis functions: ![psi_trial.png](Images%20and%20Equations/psi_trial.png)= the p-orbitals part of the conjugated p-system (orthogonal to the plane of the molecule), which are normalized. 
2. 𝐻𝑖𝑗 = 𝛼 when i = j (on-site energy of an electron on atom i). 
3. 𝐻𝑖𝑗 = 𝛽 when two atoms are neighboring one another.  
   - In a linear molecule, this means that j = i + 1 only, but in cyclic systems, j = i + 1, and when i = 1, j = n and i = n, j = 1. 
4. S = n x n identity matrix (I) (since our basis set is orthonormal), as Sij represents the overlap of the basis function.  
5. The number of atoms within the conjugated molecule = n, yielding the dimension of the matrix. 

**_The Goal of the Project_**:
As the number of atoms in a conjugated system increases, calculating π-molecular orbital energies by hand becomes difficult. This project implements an algorithm in Python to: 

1. Build and solve the Hückel matrix for any conjugated system with n atoms 
   a. Subgoal: Allow for user generated input of any molecule (custom adjacency matrix).
2. Output the TOTAL molecular orbital energy for the molecule
3. Compare the energy of the system to the sum of n-ethene’s π-MO energies (as a reference), 
4. Analyze how conjugation affects molecular stability—does it increase linearly, exponentially, or neither? 

**_References_**:

(1)Gevorg, D. S. Conjugated, Cumulated, and Isolated Dienes. Chemistry Steps. https://www.chemistrysteps.com/resonance-and-conjugated-dienes/.  

(2)Donald Allen Macquarrie; John Douglas Simon. Physical Chemistry: A Molecular Approach; Sausalito, Calif. Univ. Science Books, 1997. 

## Features
This project implements a physical chemistry concept, Hückel Molecular Orbital (HMO) Theory to approximate π-molecular orbital energies 
of linear and cyclic conjugated molecules. It also allows for comparison of these relative energies to a number of ethene molecules that
approximate the system as isolated (rather than conjugated) π-bonds, yielding E_stabilization values. The following features are included: 
* **Linear and Cyclic Conjugation Support:** Users can specify the number of carbon atoms and π-electrons in both linear and cyclic molecules.


* **Adjacency Matrix Construction:** Automatically generates the appropriate connectivity matrix based on user input of the molecule type (the 'mode').
  * Additional support allows the user to input a custom adjacency matrix if desired (by leaving the third input in HMO_calculation() blank).


* **Molecular Orbital Analysis:** 
  * Uses np.linalg.eigh() to diagonalize the generated Hückel matrix and calculate orbital energies (eigenvalues).
  * Handles degenerate (same) energy orbitals/close eigenvalue clustering using a grouping-method that incorporates a tolerance.
  * Sorts and fills orbitals from low to high energy, following key physical chemistry principles (Aufbau, Pauli Exclusion, Hund's Rule).


* **Total π-Energy Calculation:** Computes the total π-electron energy of the system from the eigenvalues of the filled molecular orbitals. 


* **Stabilization Energy Estimation:** Compares the computed total π-electron energy to a reference linear system (ethene) to estimate the stabilization of conjugation.


* **Test Cases/Validation:** Includes test cases for validation of the algorithm against molecules with either analytical or near-analytical/well-characterized HMO theory solutions like ethene and benzene.


* Tolerance/Machine Epsilon Awareness: Floating point comparisons implement np.isclose() to avoid false conclusions drawn from test cases. 
  * This is ESPECIALLY important for solutions that are numerically approximated (once n becomes very large).

## Usage
For instance, let's look at a linear 4 atom example, 1,3-butadiene: 
![butadiene.png](Images%20and%20Equations/butadiene.png)
Numbered lewis structure representation of 1,3-butadiene (**_from: Molecule of the Month - Butadiene_**)


1,3-butadiene has n = 4 carbon atoms, and two π-bonds (so 4 π-electrons). 
To calculate the relative stability of 1,3-butadiene in comparison to n/2 ethene molecules, let n = 4 and num_Pi_electrons = 4. 
Thus, call the HMO_calculation1(4,4,'linear') function, which is specific for calculating the stabilization energy of LINEAR molecules.

You should see the following output in the local terminal:
![HMO_butadiene_output.png](Images%20and%20Equations/HMO_butadiene_output.png)


However, for those that are not as familiar with organic chemistry, there are already pre-determined examples written in a main function at the end of the HMO Algorithm: 
1) Example 1 allows the user to calculate the E_stabilization energies for a series of linear conjugated molecules with 
an increasing number of carbon atoms. E_stabilization vs n (number of carbon atoms) is plotted and saved as a figure so
the user can visualize what kind of relationship E_stabilization has with an increasing number of carbon atoms. 


2) Example 2 is quite similar to example 1, however, it calculates E_stabilization for different cyclic molecules and
plots the result vs the number of carbon atoms (n). 


3) Example 3 includes a few test cases. To run the test cases, uncomment the lines of code!

If you would like to input a specific molecule that you are interested in by hand, simply determine n (number of carbon atoms), 
the number of pi electrons (num_Pi_electrons), and leave the "mode" empty, like this:


molecule_of_choice = HMO(n, num_Pi_electrons,  )

You will then be prompted to enter the adjacency matrix by hand (row by row), according to the connectivity of the molecule. If atom 1 and 2 are connected, the (1,2) and (2,1) 
entries should be populated with a 1. Any atom that is not connected to the atom of choice should be marked with a 0.  

## Testing 
To ensure the functions and helper functions are working correctly, consider the following test case (which is actually available in the main function): 

**test_case 1:** HMO_calculation1(2,2, 'linear')

Ethene, the molecule that is used to calculate the E_stabilization values in HMO_calculation1(n, num_Pi_electrons) and HMO_calculation2(n, num_Pi_electrons), has an analytical HMO Theory solution that can be found easily on the internet. Ethene has two carbon atoms and two pi-electrons within its system of conjugation, therefore the Huckel Matrix would be a 2 x 2 matrix. The well-characterized pi-molecular orbital energy for ethene is 2beta. 
In this algorithm, 𝛽 = -1. Therefore, by running: HMO_calculation1(2,2) and receiving an output of E_stabilization = -2.0, the helper functions and HMO_calculation1() function can be considered correct.

![ethene.png](Images%20and%20Equations/ethene.png)

The lewis structure representation of ethene (**_from: Chemistry LibreTexts_**)

**test case 2:** HMO_calculation(16,16,'linear')
This case tests the stability of the functions and the helper functions to determine if they are able to calculate large determinants, and handle small value calculations.

**test case 3:** HMO_calculation(6, 6, 'cyclic')
This cases tests the cyclic mode of the HMO_calculation() function, and by association, the generate_adjacency_matrix_cyclic()
function. There is a well-characterized HMO Theory solution for benzene, a cyclic conjugated (aromatic) molecule with 6 carbon atoms (n) and
6 pi-electrons (num_Pi_electrons). In literature, the relative E_total for benzene = -8.0, and the E_stabilization = -2.0 
compared to n/2 ethene molecules. Since this algorithm is giving approximate solutions to matrices with large values of n,
the np.isclose function is being used to account for machine epsilon errors.


![benzene.png](Images%20and%20Equations/benzene.png)
Skeletal structure representation of benzene (_**from: SigmaAldrich**_)

**References:**

(1)Gevorg, D. S. Conjugated, Cumulated, and Isolated Dienes. Chemistry Steps. https://www.chemistrysteps.com/resonance-and-conjugated-dienes/.  

(2)Donald Allen Macquarrie; John Douglas Simon. Physical Chemistry: A Molecular Approach; Sausalito, Calif. Univ. Science Books, 1997. 

(3) May, P. Butadiene - Molecule of the Month June 2015 [Archived Version]. 2017. https://doi.org/10.6084/m9.figshare.5259811.v1.

(4) 4.13C: Hückel MO Theory. Chemistry LibreTexts. https://chem.libretexts.org/Bookshelves/Inorganic_Chemistry/Map%3A_Inorganic_Chemistry_(Housecroft)/04%3A_Experimental_techniques/4.13%3A_Computational_Methods/4.13C%3A_Huckel_MO_Theory.


(5) Structure and Bonding in Ethene: The \(\pi\) Bond. Chemistry LibreTexts. https://chem.libretexts.org/Bookshelves/Organic_Chemistry/Supplemental_Modules_(Organic_Chemistry)/Alkenes/Properties_of_Alkenes/Structure_and_Bonding_in_Ethene-The_Pi_Bond.

(6) Sigma Aldrich. NMR Chemical Shifts of Impurities. Merck 2025.

## Authors and acknowledgments
I want to thank Dr. Crifo for an amazing semester of Math 260 and for teaching me about the awesome-ness of Python!

