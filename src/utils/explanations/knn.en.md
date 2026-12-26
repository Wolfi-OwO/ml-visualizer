k-nearest neighbors does not train. There are no weights, no model, nothing between data and
prediction: the training points *are* the model. When a new point arrives, the method
measures the distance to all known points, takes the k closest and adopts the class that
occurs most often among them.

So everything depends on k. A k of 1 simply copies the closest neighbor, which turns every
single outlier into law. A very large k averages so far across the point cloud that the
larger class wins in the end, wherever the new point lies. With an even k ties are possible,
and this implementation bluntly resolves them in favour of class A, one reason to choose an
odd k.

The price for having no training: every single prediction has to compute all distances
again. With ten points you do not notice, with ten million you do.
