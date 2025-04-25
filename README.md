# Math 260 Final Project



## Getting started

To make it easy for you to get started with GitLab, here's a list of recommended next steps.

Already a pro? Just edit this README.md and make it your own. Want to make it easy? [Use the template at the bottom](#editing-this-readme)!

## Add your files

- [ ] [Create](https://docs.gitlab.com/ee/user/project/repository/web_editor.html#create-a-file) or [upload](https://docs.gitlab.com/ee/user/project/repository/web_editor.html#upload-a-file) files
- [ ] [Add files using the command line](https://docs.gitlab.com/topics/git/add_files/#add-files-to-a-git-repository) or push an existing Git repository with the following command:

```
cd existing_repo
git remote add origin https://gitlab.oit.duke.edu/ker64/math-260-final-project.git
git branch -M main
git push -uf origin main
```

## Integrate with your tools

- [ ] [Set up project integrations](https://gitlab.oit.duke.edu/ker64/math-260-final-project/-/settings/integrations)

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

_**What is Hückel Molecular Orbital Theory?**_
![localized-and-delocalized-electrons-in-dienes.png](localized-and-delocalized-electrons-in-dienes.png)
From: Chemistry Steps

Hückel Molecular Orbital (HMO) theory is a simplified quantum mechanical method used to approximate the energy levels of π (pi) molecular orbitals in conjugated systems. These systems consist of alternating double and single bonds, with overlapping p-orbitals orthogonal to the molecular plane. The π electrons in these systems are delocalized, meaning they are shared across multiple atoms rather than localized between specific pairs.

In HMO theory, this delocalized π system can be modeled as a quantum "box" in which electrons reside. The larger the box (i.e., the more conjugated atoms), the more spatial freedom the electrons have, which reduces electron-electron repulsion and lowers the molecule’s overall energy.

At the heart of quantum chemistry is **the time-independent Schrödinger equation**: 
![Schrodinger eq.png](Schrodinger%20eq.png)

Here 
Ψ(𝑥) is the wavefunction or mathematical representation of the electron and 
![H_hat.png](H_hat.png) represents the Hamiltonian operator, typically written as:
![hamiltonian.png](hamiltonian.png)

Solving this equation yields quantized (or discrete) energy levels. Analytical solutions to the Schrödinger equation can be found for single-electron systems. However, for systems with more than one electron (like conjugated molecules), solving this exactly becomes intractable. Instead, we must find a way to approximate the solution.  

One common approximation method is the linear variational principle, which assumes a trial wavefunction that is a linear combination of basis functions: 
![variational_principe_sum.png](variational_principe_sum.png)
A nice result arises that ![E_trial.png](E_trial.png) = ![E_trial_value.png](E_trial_value.png)

Substituting ![psi_trial.png](psi_trial.png)
into the definition of ![E_trial.png](E_trial.png) and minimizing ![E_trial.png](E_trial.png) by setting dE = 0 yields a system of linear equations:  
![variational_principle_systemsofeq.png](variational_principle_systemsofeq.png) or H**c** = ES**c**

The above is a generalized eigenvalue problem, which can be solved relatively simply using the idea that det(H-ES) = 0 or: 
![eigenvalueproblem_solution.png](eigenvalueproblem_solution.png)
Solving this determinant yields a characteristic polynomial whose roots are the approximate energy levels of the system.  

In HMO theory, several key assumptions are made to simplify the determinant even further:  
1. Basis functions: ![psi_trial.png](psi_trial.png)= the p-orbitals part of the conjugated p-system (orthogonal to the plane of the molecule), which are normalized. 
2. 𝐻𝑖𝑗 = 𝛼 when i = j (on-site energy of an electron on atom i). 
3. 𝐻𝑖𝑗 = 𝛽 when two atoms are neighboring one another.  
   - In a linear molecule, this means that j = i + 1 only, but in cyclic systems, j = i + 1, and when i = 1, j = n and i = n, j = 1. 
4. S = n x n identity matrix (I) (since our basis set is orthonormal), as Sij represents the overlap of the basis function.  
5. The number of atoms within the conjugated molecule = n, yielding the dimension of the matrix. 

**_The Goal of the Project_**:
As the number of atoms in a conjugated system increases, calculating π-molecular orbital energies by hand becomes difficult. This project implements an algorithm in Python to: 

1. Build and solve the Hückel matrix for any conjugated system with n atoms 
2. Output the molecular orbital energies, 
3. Compare the energy of the system to the sum of ethene’s π-MO energies (as a reference), 
4. Analyze how conjugation affects molecular stability—does it increase linearly, exponentially, or neither? 

**_References:**_ 

(1)Gevorg, D. S. Conjugated, Cumulated, and Isolated Dienes. Chemistry Steps. https://www.chemistrysteps.com/resonance-and-conjugated-dienes/.  

(2)Donald Allen Macquarrie; John Douglas Simon. Physical Chemistry: A Molecular Approach; Sausalito, Calif. Univ. Science Books, 1997. 
## Badges
On some READMEs, you may see small images that convey metadata, such as whether or not all the tests are passing for the project. You can use Shields to add some to your README. Many services also have instructions for adding a badge.

## Visuals
Depending on what you are making, it can be a good idea to include screenshots or even a video (you'll frequently see GIFs rather than actual videos). Tools like ttygif can help, but check out Asciinema for a more sophisticated method.

## Installation
Within a particular ecosystem, there may be a common way of installing things, such as using Yarn, NuGet, or Homebrew. However, consider the possibility that whoever is reading your README is a novice and would like more guidance. Listing specific steps helps remove ambiguity and gets people to using your project as quickly as possible. If it only runs in a specific context like a particular programming language version or operating system or has dependencies that have to be installed manually, also add a Requirements subsection.

## Usage
Use examples liberally, and show the expected output if you can. It's helpful to have inline the smallest example of usage that you can demonstrate, while providing links to more sophisticated examples if they are too long to reasonably include in the README.

## Support
Tell people where they can go to for help. It can be any combination of an issue tracker, a chat room, an email address, etc.

## Roadmap
If you have ideas for releases in the future, it is a good idea to list them in the README.

## Contributing
State if you are open to contributions and what your requirements are for accepting them.

For people who want to make changes to your project, it's helpful to have some documentation on how to get started. Perhaps there is a script that they should run or some environment variables that they need to set. Make these steps explicit. These instructions could also be useful to your future self.

You can also document commands to lint the code or run tests. These steps help to ensure high code quality and reduce the likelihood that the changes inadvertently break something. Having instructions for running tests is especially helpful if it requires external setup, such as starting a Selenium server for testing in a browser.

## Authors and acknowledgment
Show your appreciation to those who have contributed to the project.

## License
For open source projects, say how it is licensed.

## Project status
If you have run out of energy or time for your project, put a note at the top of the README saying that development has slowed down or stopped completely. Someone may choose to fork your project or volunteer to step in as a maintainer or owner, allowing your project to keep going. You can also make an explicit request for maintainers.
