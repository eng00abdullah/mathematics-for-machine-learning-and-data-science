# Conclusion

End of Week 3. The main things to carry forward:

- A vector has magnitude and direction. L1 norm is the taxicab distance, L2 norm is the straight-line length, and L2 is the default.
- Vectors add and subtract component by component, scale by a scalar, and the distance between two vectors is the norm of their difference.
- The dot product $x \cdot y = \sum x_i y_i$ also equals $\|x\|\|y\|\cos\theta$. Zero means orthogonal, positive means same side, negative means opposite side.
- Matrix times vector is stacked dot products, and it is how systems of equations and neural network layers are written.
- A matrix is a linear transformation. Its columns are where $(1,0)$ and $(0,1)$ land.
- Matrix multiplication composes transformations, and order matters: $BA$ means $A$ first.
- The identity matrix $I$ changes nothing. The inverse $A^{-1}$ undoes $A$, and it exists exactly when $A$ is non-singular, i.e. $\det(A) \neq 0$.
- A one-layer neural network (perceptron) is a dot product plus bias plus activation; bigger networks are matrix products layer after layer.

Next steps in the course are the graded quiz and the programming assignment, where matrix multiplication is used to implement pieces of a neural network in Python.
